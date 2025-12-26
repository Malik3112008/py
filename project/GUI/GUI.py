import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
                             QMessageBox, QTabWidget, QComboBox, QDateEdit)
from PyQt5.QtCore import QDate, Qt
from PyQt5.QtGui import QFont
import sqlite3

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect('library.db')
        self.create_tables()
    
    def create_tables(self):
        cursor = self.conn.cursor()
        
        # Tabel Buku
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                isbn TEXT UNIQUE NOT NULL,
                quantity INTEGER NOT NULL,
                available INTEGER NOT NULL
            )
        ''')
        
        # Tabel Anggota
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                phone TEXT NOT NULL,
                address TEXT NOT NULL
            )
        ''')
        
        # Tabel Peminjaman
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS loans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL,
                member_id INTEGER NOT NULL,
                loan_date TEXT NOT NULL,
                return_date TEXT,
                status TEXT NOT NULL,
                FOREIGN KEY (book_id) REFERENCES books (id),
                FOREIGN KEY (member_id) REFERENCES members (id)
            )
        ''')
        
        self.conn.commit()
    
    # CRUD Operations for Books
    def add_book(self, title, author, isbn, quantity):
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO books (title, author, isbn, quantity, available)
                VALUES (?, ?, ?, ?, ?)
            ''', (title, author, isbn, quantity, quantity))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def get_all_books(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM books')
        return cursor.fetchall()
    
    # CRUD Operations for Members
    def add_member(self, name, email, phone, address):
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO members (name, email, phone, address)
                VALUES (?, ?, ?, ?)
            ''', (name, email, phone, address))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def get_all_members(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM members')
        return cursor.fetchall()
    
    # Loan Operations
    def borrow_book(self, book_id, member_id, loan_date, return_date):
        cursor = self.conn.cursor()
        
        # Check book availability
        cursor.execute('SELECT available FROM books WHERE id = ?', (book_id,))
        available = cursor.fetchone()[0]
        
        if available > 0:
            # Add loan record
            cursor.execute('''
                INSERT INTO loans (book_id, member_id, loan_date, return_date, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (book_id, member_id, loan_date, return_date, 'Borrowed'))
            
            # Update book availability
            cursor.execute('''
                UPDATE books SET available = available - 1 WHERE id = ?
            ''', (book_id,))
            
            self.conn.commit()
            return True
        return False
    
    def return_book(self, loan_id):
        cursor = self.conn.cursor()
        
        # Get book_id from loan
        cursor.execute('SELECT book_id FROM loans WHERE id = ?', (loan_id,))
        book_id = cursor.fetchone()[0]
        
        # Update loan status
        cursor.execute('''
            UPDATE loans SET status = 'Returned', return_date = DATE('now')
            WHERE id = ?
        ''', (loan_id,))
        
        # Update book availability
        cursor.execute('''
            UPDATE books SET available = available + 1 WHERE id = ?
        ''', (book_id,))
        
        self.conn.commit()
        return True
    
    def get_active_loans(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT l.id, b.title, m.name, l.loan_date, l.return_date
            FROM loans l
            JOIN books b ON l.book_id = b.id
            JOIN members m ON l.member_id = m.id
            WHERE l.status = 'Borrowed'
        ''')
        return cursor.fetchall()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.setWindowTitle("Sistem Manajemen Perpustakaan")
        self.setGeometry(100, 100, 900, 600)
        
        # Create main widget and layout
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        self.main_layout = QVBoxLayout()
        self.main_widget.setLayout(self.main_layout)
        
        # Create tab widget
        self.tabs = QTabWidget()
        self.main_layout.addWidget(self.tabs)
        
        # Create tabs
        self.create_books_tab()
        self.create_members_tab()
        self.create_loans_tab()
        self.create_dashboard_tab()
        
        # Status bar
        self.status_bar = self.statusBar()
        self.status_bar.showMessage("Sistem Manajemen Perpustakaan siap digunakan")
    
    def create_books_tab(self):
        # Book tab widget
        book_tab = QWidget()
        self.tabs.addTab(book_tab, "Buku")
        
        # Book tab layout
        book_layout = QVBoxLayout()
        book_tab.setLayout(book_layout)
        
        # Add book form
        add_book_group = QWidget()
        add_book_layout = QHBoxLayout()
        add_book_group.setLayout(add_book_layout)
        
        self.book_title_input = QLineEdit()
        self.book_title_input.setPlaceholderText("Judul Buku")
        self.book_author_input = QLineEdit()
        self.book_author_input.setPlaceholderText("Penulis")
        self.book_isbn_input = QLineEdit()
        self.book_isbn_input.setPlaceholderText("ISBN")
        self.book_quantity_input = QLineEdit()
        self.book_quantity_input.setPlaceholderText("Jumlah")
        
        add_book_btn = QPushButton("Tambah Buku")
        add_book_btn.clicked.connect(self.add_book)
        
        add_book_layout.addWidget(self.book_title_input)
        add_book_layout.addWidget(self.book_author_input)
        add_book_layout.addWidget(self.book_isbn_input)
        add_book_layout.addWidget(self.book_quantity_input)
        add_book_layout.addWidget(add_book_btn)
        
        book_layout.addWidget(add_book_group)
        
        # Books table
        self.books_table = QTableWidget()
        self.books_table.setColumnCount(6)
        self.books_table.setHorizontalHeaderLabels(["ID", "Judul", "Penulis", "ISBN", "Jumlah", "Tersedia"])
        self.books_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.books_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        book_layout.addWidget(self.books_table)
        
        # Load books data
        self.load_books_data()
    
    def create_members_tab(self):
        # Member tab widget
        member_tab = QWidget()
        self.tabs.addTab(member_tab, "Anggota")
        
        # Member tab layout
        member_layout = QVBoxLayout()
        member_tab.setLayout(member_layout)
        
        # Add member form
        add_member_group = QWidget()
        add_member_layout = QHBoxLayout()
        add_member_group.setLayout(add_member_layout)
        
        self.member_name_input = QLineEdit()
        self.member_name_input.setPlaceholderText("Nama")
        self.member_email_input = QLineEdit()
        self.member_email_input.setPlaceholderText("Email")
        self.member_phone_input = QLineEdit()
        self.member_phone_input.setPlaceholderText("Telepon")
        self.member_address_input = QLineEdit()
        self.member_address_input.setPlaceholderText("Alamat")
        
        add_member_btn = QPushButton("Tambah Anggota")
        add_member_btn.clicked.connect(self.add_member)
        
        add_member_layout.addWidget(self.member_name_input)
        add_member_layout.addWidget(self.member_email_input)
        add_member_layout.addWidget(self.member_phone_input)
        add_member_layout.addWidget(self.member_address_input)
        add_member_layout.addWidget(add_member_btn)
        
        member_layout.addWidget(add_member_group)
        
        # Members table
        self.members_table = QTableWidget()
        self.members_table.setColumnCount(5)
        self.members_table.setHorizontalHeaderLabels(["ID", "Nama", "Email", "Telepon", "Alamat"])
        self.members_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.members_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        member_layout.addWidget(self.members_table)
        
        # Load members data
        self.load_members_data()
    
    def create_loans_tab(self):
        # Loan tab widget
        loan_tab = QWidget()
        self.tabs.addTab(loan_tab, "Peminjaman")
        
        # Loan tab layout
        loan_layout = QVBoxLayout()
        loan_tab.setLayout(loan_layout)
        
        # Borrow book form
        borrow_group = QWidget()
        borrow_layout = QHBoxLayout()
        borrow_group.setLayout(borrow_layout)
        
        self.book_combo = QComboBox()
        self.member_combo = QComboBox()
        self.loan_date_edit = QDateEdit()
        self.loan_date_edit.setDate(QDate.currentDate())
        self.return_date_edit = QDateEdit()
        self.return_date_edit.setDate(QDate.currentDate().addDays(14))
        
        borrow_btn = QPushButton("Pinjam Buku")
        borrow_btn.clicked.connect(self.borrow_book)
        
        borrow_layout.addWidget(self.book_combo)
        borrow_layout.addWidget(self.member_combo)
        borrow_layout.addWidget(QLabel("Tanggal Pinjam:"))
        borrow_layout.addWidget(self.loan_date_edit)
        borrow_layout.addWidget(QLabel("Tanggal Kembali:"))
        borrow_layout.addWidget(self.return_date_edit)
        borrow_layout.addWidget(borrow_btn)
        
        loan_layout.addWidget(borrow_group)
        
        # Active loans table
        self.loans_table = QTableWidget()
        self.loans_table.setColumnCount(6)
        self.loans_table.setHorizontalHeaderLabels(["ID", "Buku", "Anggota", "Tanggal Pinjam", "Tanggal Kembali", "Aksi"])
        self.loans_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.loans_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        loan_layout.addWidget(self.loans_table)
        
        # Load loans data
        self.load_loans_data()
        self.update_combo_boxes()
    
    def create_dashboard_tab(self):
        # Dashboard tab widget
        dashboard_tab = QWidget()
        self.tabs.addTab(dashboard_tab, "Dashboard")
        
        # Dashboard layout
        dashboard_layout = QVBoxLayout()
        dashboard_tab.setLayout(dashboard_layout)
        
        # Stats widgets
        stats_group = QWidget()
        stats_layout = QHBoxLayout()
        stats_group.setLayout(stats_layout)
        
        # Book stats
        book_stats = QWidget()
        book_stats_layout = QVBoxLayout()
        book_stats.setLayout(book_stats_layout)
        
        total_books_label = QLabel("Total Buku:")
        total_books_label.setFont(QFont('Arial', 12, QFont.Bold))
        self.total_books_value = QLabel("0")
        self.total_books_value.setFont(QFont('Arial', 24))
        
        available_books_label = QLabel("Buku Tersedia:")
        available_books_label.setFont(QFont('Arial', 12, QFont.Bold))
        self.available_books_value = QLabel("0")
        self.available_books_value.setFont(QFont('Arial', 24))
        
        book_stats_layout.addWidget(total_books_label)
        book_stats_layout.addWidget(self.total_books_value)
        book_stats_layout.addWidget(available_books_label)
        book_stats_layout.addWidget(self.available_books_value)
        
        # Member stats
        member_stats = QWidget()
        member_stats_layout = QVBoxLayout()
        member_stats.setLayout(member_stats_layout)
        
        total_members_label = QLabel("Total Anggota:")
        total_members_label.setFont(QFont('Arial', 12, QFont.Bold))
        self.total_members_value = QLabel("0")
        self.total_members_value.setFont(QFont('Arial', 24))
        
        active_loans_label = QLabel("Peminjaman Aktif:")
        active_loans_label.setFont(QFont('Arial', 12, QFont.Bold))
        self.active_loans_value = QLabel("0")
        self.active_loans_value.setFont(QFont('Arial', 24))
        
        member_stats_layout.addWidget(total_members_label)
        member_stats_layout.addWidget(self.total_members_value)
        member_stats_layout.addWidget(active_loans_label)
        member_stats_layout.addWidget(self.active_loans_value)
        
        stats_layout.addWidget(book_stats)
        stats_layout.addWidget(member_stats)
        
        dashboard_layout.addWidget(stats_group)
        
        # Recent activity
        recent_activity_label = QLabel("Aktivitas Terakhir:")
        recent_activity_label.setFont(QFont('Arial', 12, QFont.Bold))
        dashboard_layout.addWidget(recent_activity_label)
        
        self.recent_activity_table = QTableWidget()
        self.recent_activity_table.setColumnCount(4)
        self.recent_activity_table.setHorizontalHeaderLabels(["Tanggal", "Aktivitas", "Buku", "Anggota"])
        self.recent_activity_table.setEditTriggers(QTableWidget.NoEditTriggers)
        dashboard_layout.addWidget(self.recent_activity_table)
        
        # Load dashboard data
        self.load_dashboard_data()
    
    # Data loading methods
    def load_books_data(self):
        books = self.db.get_all_books()
        self.books_table.setRowCount(len(books))
        
        for row, book in enumerate(books):
            for col, data in enumerate(book):
                item = QTableWidgetItem(str(data))
                item.setTextAlignment(Qt.AlignCenter)
                self.books_table.setItem(row, col, item)
    
    def load_members_data(self):
        members = self.db.get_all_members()
        self.members_table.setRowCount(len(members))
        
        for row, member in enumerate(members):
            for col, data in enumerate(member):
                item = QTableWidgetItem(str(data))
                item.setTextAlignment(Qt.AlignCenter)
                self.members_table.setItem(row, col, item)
    
    def load_loans_data(self):
        loans = self.db.get_active_loans()
        self.loans_table.setRowCount(len(loans))
        
        for row, loan in enumerate(loans):
            for col, data in enumerate(loan[:5]):  # Skip the last column (status)
                item = QTableWidgetItem(str(data))
                item.setTextAlignment(Qt.AlignCenter)
                self.loans_table.setItem(row, col, item)
            
            # Add return button
            return_btn = QPushButton("Kembalikan")
            return_btn.clicked.connect(lambda _, loan_id=loan[0]: self.return_book(loan_id))
            self.loans_table.setCellWidget(row, 5, return_btn)
    
    def load_dashboard_data(self):
        # Get stats
        cursor = self.db.conn.cursor()
        
        # Book stats
        cursor.execute('SELECT COUNT(*), SUM(available) FROM books')
        total_books, available_books = cursor.fetchone()
        self.total_books_value.setText(str(total_books))
        self.available_books_value.setText(str(available_books))
        
        # Member stats
        cursor.execute('SELECT COUNT(*) FROM members')
        total_members = cursor.fetchone()[0]
        self.total_members_value.setText(str(total_members))
        
        # Active loans
        cursor.execute('SELECT COUNT(*) FROM loans WHERE status = "Borrowed"')
        active_loans = cursor.fetchone()[0]
        self.active_loans_value.setText(str(active_loans))
        
        # Recent activity
        cursor.execute('''
            SELECT l.loan_date, 'Peminjaman', b.title, m.name
            FROM loans l
            JOIN books b ON l.book_id = b.id
            JOIN members m ON l.member_id = m.id
            ORDER BY l.loan_date DESC
            LIMIT 10
        ''')
        recent_activity = cursor.fetchall()
        
        self.recent_activity_table.setRowCount(len(recent_activity))
        for row, activity in enumerate(recent_activity):
            for col, data in enumerate(activity):
                item = QTableWidgetItem(str(data))
                item.setTextAlignment(Qt.AlignCenter)
                self.recent_activity_table.setItem(row, col, item)
    
    def update_combo_boxes(self):
        # Update book combo
        self.book_combo.clear()
        books = self.db.get_all_books()
        for book in books:
            self.book_combo.addItem(f"{book[1]} by {book[2]}", book[0])
        
        # Update member combo
        self.member_combo.clear()
        members = self.db.get_all_members()
        for member in members:
            self.member_combo.addItem(member[1], member[0])
    
    # Action methods
    def add_book(self):
        title = self.book_title_input.text()
        author = self.book_author_input.text()
        isbn = self.book_isbn_input.text()
        quantity = self.book_quantity_input.text()
        
        if not all([title, author, isbn, quantity]):
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return
        
        try:
            quantity = int(quantity)
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Jumlah harus angka!")
            return
        
        if self.db.add_book(title, author, isbn, quantity):
            QMessageBox.information(self, "Sukses", "Buku berhasil ditambahkan!")
            self.load_books_data()
            self.load_dashboard_data()
            self.update_combo_boxes()
            
            # Clear inputs
            self.book_title_input.clear()
            self.book_author_input.clear()
            self.book_isbn_input.clear()
            self.book_quantity_input.clear()
        else:
            QMessageBox.warning(self, "Peringatan", "ISBN sudah ada di database!")
    
    def add_member(self):
        name = self.member_name_input.text()
        email = self.member_email_input.text()
        phone = self.member_phone_input.text()
        address = self.member_address_input.text()
        
        if not all([name, email, phone, address]):
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return
        
        if self.db.add_member(name, email, phone, address):
            QMessageBox.information(self, "Sukses", "Anggota berhasil ditambahkan!")
            self.load_members_data()
            self.load_dashboard_data()
            self.update_combo_boxes()
            
            # Clear inputs
            self.member_name_input.clear()
            self.member_email_input.clear()
            self.member_phone_input.clear()
            self.member_address_input.clear()
        else:
            QMessageBox.warning(self, "Peringatan", "Email sudah ada di database!")
    
    def borrow_book(self):
        book_id = self.book_combo.currentData()
        member_id = self.member_combo.currentData()
        loan_date = self.loan_date_edit.date().toString("yyyy-MM-dd")
        return_date = self.return_date_edit.date().toString("yyyy-MM-dd")
        
        if not all([book_id, member_id, loan_date, return_date]):
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return
        
        if self.db.borrow_book(book_id, member_id, loan_date, return_date):
            QMessageBox.information(self, "Sukses", "Buku berhasil dipinjam!")
            self.load_loans_data()
            self.load_dashboard_data()
            self.load_books_data()
        else:
            QMessageBox.warning(self, "Peringatan", "Buku tidak tersedia!")
    
    def return_book(self, loan_id):
        if self.db.return_book(loan_id):
            QMessageBox.information(self, "Sukses", "Buku berhasil dikembalikan!")
            self.load_loans_data()
            self.load_dashboard_data()
            self.load_books_data()
        else:
            QMessageBox.warning(self, "Error", "Gagal mengembalikan buku!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())