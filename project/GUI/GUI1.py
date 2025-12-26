import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
                             QMessageBox, QTabWidget, QDialog, QFormLayout, QDialogButtonBox,
                             QToolBar, QFileDialog, QDateEdit, QAction, QHeaderView, QSpinBox)
from PyQt5.QtCore import QDate, Qt, QSize
from PyQt5.QtGui import QFont, QPalette, QColor
from fpdf import FPDF
import sqlite3
import bcrypt
from datetime import datetime, timedelta

class DatabaseManager:
    def __init__(self):
        self.db_name = "library.db"
        self.create_tables()
        self.migrate_schema()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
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
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS members (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT UNIQUE NOT NULL,
                        phone TEXT NOT NULL
                    )
                ''')
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS loans (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        book_id INTEGER NOT NULL,
                        member_id INTEGER NOT NULL,
                        loan_date TEXT NOT NULL,
                        due_date TEXT NOT NULL,
                        return_date TEXT,
                        status TEXT NOT NULL,
                        fine_amount REAL DEFAULT 0,
                        FOREIGN KEY (book_id) REFERENCES books (id),
                        FOREIGN KEY (member_id) REFERENCES members (id)
                    )
                ''')
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE NOT NULL,
                        password BLOB NOT NULL,
                        role TEXT NOT NULL
                    )
                ''')
                cursor.execute("SELECT COUNT(*) FROM users WHERE username = 'admin'")
                if cursor.fetchone()[0] == 0:
                    hashed_password = bcrypt.hashpw("admin123".encode(), bcrypt.gensalt())
                    cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)',
                                ('admin', hashed_password, 'admin'))
                conn.commit()
        except sqlite3.Error as e:
            print(f"Error database: {e}")
            raise

    def migrate_schema(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                # Check if due_date column exists in loans table
                cursor.execute("PRAGMA table_info(loans)")
                columns = [info[1] for info in cursor.fetchall()]
                if 'due_date' not in columns:
                    cursor.execute('ALTER TABLE loans ADD COLUMN due_date TEXT NOT NULL DEFAULT "2025-01-01"')
                    # Update existing rows with a default due_date (e.g., 14 days from loan_date)
                    cursor.execute('SELECT id, loan_date FROM loans WHERE due_date = "2025-01-01"')
                    for loan_id, loan_date in cursor.fetchall():
                        loan_date_obj = datetime.strptime(loan_date, "%Y-%m-%d")
                        due_date = (loan_date_obj + timedelta(days=14)).strftime("%Y-%m-%d")
                        cursor.execute('UPDATE loans SET due_date = ? WHERE id = ?', (due_date, loan_id))
                    conn.commit()
        except sqlite3.Error as e:
            print(f"Schema migration error: {e}")

    def authenticate_user(self, username, password):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT password, role, id, username FROM users WHERE username = ?', (username,))
                user = cursor.fetchone()
                if user:
                    print(f"Hash tersimpan untuk {username}: {user[0]}")  # Debug
                    stored_hash = user[0] if isinstance(user[0], bytes) else user[0].encode()
                    if not stored_hash.startswith(b'$2b$'):
                        print(f"Format hash tidak valid untuk pengguna {username}")
                        return None
                    if bcrypt.checkpw(password.encode(), stored_hash):
                        print(f"Autentikasi berhasil untuk {username}")
                        return user
                    else:
                        print(f"Kata sandi salah untuk {username}")
                print(f"Pengguna {username} tidak ditemukan")
                return None
        except (sqlite3.Error, ValueError) as e:
            print(f"Error autentikasi: {e}")
            return None

    def get_all_books(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT * FROM books ORDER BY title')
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return []

    def get_all_members(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT * FROM members ORDER BY name')
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return []

    def get_all_loans(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT l.id, b.title, m.name, l.loan_date, l.due_date, 
                           l.return_date, l.status, l.fine_amount
                    FROM loans l
                    JOIN books b ON l.book_id = b.id
                    JOIN members m ON l.member_id = m.id
                    ORDER BY l.loan_date DESC
                ''')
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return []

    def add_book(self, title, author, isbn, quantity):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('INSERT INTO books (title, author, isbn, quantity, available) VALUES (?, ?, ?, ?, ?)',
                              (title, author, isbn, quantity, quantity))
                conn.commit()
                return True, "Buku berhasil ditambahkan!"
        except sqlite3.IntegrityError:
            return False, "ISBN sudah ada dalam database!"
        except sqlite3.Error as e:
            return False, f"Gagal menambahkan buku: {str(e)}"

    def add_member(self, name, email, phone):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('INSERT INTO members (name, email, phone) VALUES (?, ?, ?)',
                              (name, email, phone))
                conn.commit()
                return True, "Anggota berhasil ditambahkan!"
        except sqlite3.IntegrityError:
            return False, "Email sudah terdaftar!"
        except sqlite3.Error as e:
            return False, f"Gagal menambahkan anggota: {str(e)}"

    def add_loan(self, book_id, member_id, loan_date, due_date):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                # Check if book is available
                cursor.execute('SELECT available FROM books WHERE id = ?', (book_id,))
                available = cursor.fetchone()[0]
                if available <= 0:
                    return False, "Buku tidak tersedia!"
                
                # Add loan
                cursor.execute('INSERT INTO loans (book_id, member_id, loan_date, due_date, status) VALUES (?, ?, ?, ?, ?)',
                              (book_id, member_id, loan_date, due_date, "Dipinjam"))
                
                # Update book availability
                cursor.execute('UPDATE books SET available = available - 1 WHERE id = ?', (book_id,))
                conn.commit()
                return True, "Peminjaman berhasil dicatat!"
        except sqlite3.Error as e:
            return False, f"Gagal mencatat peminjaman: {str(e)}"

    def return_loan(self, loan_id, return_date):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                # Get loan details
                cursor.execute('SELECT book_id, due_date FROM loans WHERE id = ? AND status = ?', 
                              (loan_id, "Dipinjam"))
                loan = cursor.fetchone()
                if not loan:
                    return False, "Peminjaman tidak ditemukan atau sudah dikembalikan!"
                
                book_id, due_date = loan
                
                # Calculate fine if overdue
                due_date_obj = datetime.strptime(due_date, "%Y-%m-%d")
                return_date_obj = datetime.strptime(return_date, "%Y-%m-%d")
                fine_amount = 0
                if return_date_obj > due_date_obj:
                    days_overdue = (return_date_obj - due_date_obj).days
                    fine_amount = days_overdue * 1000  # 1000 per day fine
                
                # Update loan
                cursor.execute('UPDATE loans SET return_date = ?, status = ?, fine_amount = ? WHERE id = ?',
                              (return_date, "Dikembalikan", fine_amount, loan_id))
                
                # Update book availability
                cursor.execute('UPDATE books SET available = available + 1 WHERE id = ?', (book_id,))
                conn.commit()
                
                message = "Buku berhasil dikembalikan!"
                if fine_amount > 0:
                    message += f" Denda: Rp {fine_amount:,.0f}"
                return True, message
        except sqlite3.Error as e:
            return False, f"Gagal mengembalikan buku: {str(e)}"

    def search_books(self, keyword):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?',
                              (f'%{keyword}%', f'%{keyword}%', f'%{keyword}%'))
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return []

    def search_members(self, keyword):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT * FROM members WHERE name LIKE ? OR email LIKE ? OR phone LIKE ?',
                              (f'%{keyword}%', f'%{keyword}%', f'%{keyword}%'))
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return []

    def delete_book(self, book_id):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT COUNT(*) FROM loans WHERE book_id = ? AND status = ?', (book_id, "Dipinjam"))
                if cursor.fetchone()[0] > 0:
                    return False, "Tidak dapat menghapus buku yang sedang dipinjam!"
                cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
                conn.commit()
                return True, "Buku berhasil dihapus!"
        except sqlite3.Error as e:
            return False, f"Gagal menghapus buku: {str(e)}"

    def delete_member(self, member_id):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT COUNT(*) FROM loans WHERE member_id = ? AND status = ?', (member_id, "Dipinjam"))
                if cursor.fetchone()[0] > 0:
                    return False, "Tidak dapat menghapus anggota yang memiliki peminjaman aktif!"
                cursor.execute('DELETE FROM members WHERE id = ?', (member_id,))
                conn.commit()
                return True, "Anggota berhasil dihapus!"
        except sqlite3.Error as e:
            return False, f"Gagal menghapus anggota: {str(e)}"

class LoginDialog(QDialog):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Login")
        self.setFixedSize(300, 150)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        
        form_layout.addRow("Username:", self.username_input)
        form_layout.addRow("Password:", self.password_input)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.authenticate)
        button_box.rejected.connect(self.reject)
        
        layout.addLayout(form_layout)
        layout.addWidget(button_box)
        self.setLayout(layout)

    def authenticate(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Username dan password harus diisi!")
            return
        
        user = self.db.authenticate_user(username, password)
        if user:
            self.user_data = user
            self.accept()
        else:
            QMessageBox.warning(self, "Error", "Username atau password salah!")

class AddBookDialog(QDialog):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Tambah Buku")
        self.setFixedSize(400, 200)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.title_input = QLineEdit()
        self.author_input = QLineEdit()
        self.isbn_input = QLineEdit()
        self.quantity_input = QSpinBox()
        self.quantity_input.setMinimum(1)
        self.quantity_input.setMaximum(1000)
        self.quantity_input.setValue(1)
        
        form_layout.addRow("Judul:", self.title_input)
        form_layout.addRow("Penulis:", self.author_input)
        form_layout.addRow("ISBN:", self.isbn_input)
        form_layout.addRow("Jumlah:", self.quantity_input)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.save_book)
        button_box.rejected.connect(self.reject)
        
        layout.addLayout(form_layout)
        layout.addWidget(button_box)
        self.setLayout(layout)

    def save_book(self):
        title = self.title_input.text().strip()
        author = self.author_input.text().strip()
        isbn = self.isbn_input.text().strip()
        quantity = self.quantity_input.value()
        
        if not all([title, author, isbn]):
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return
        
        success, message = self.db.add_book(title, author, isbn, quantity)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", message)

class AddMemberDialog(QDialog):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Tambah Anggota")
        self.setFixedSize(400, 150)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.name_input = QLineEdit()
        self.email_input = QLineEdit()
        self.phone_input = QLineEdit()
        
        form_layout.addRow("Nama:", self.name_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Telepon:", self.phone_input)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.save_member)
        button_box.rejected.connect(self.reject)
        
        layout.addLayout(form_layout)
        layout.addWidget(button_box)
        self.setLayout(layout)

    def save_member(self):
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()
        
        if not all([name, email, phone]):
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return
        
        success, message = self.db.add_member(name, email, phone)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", message)

class AddLoanDialog(QDialog):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Peminjaman Baru")
        self.setFixedSize(400, 200)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        # Get available books and members
        self.books = [(book[0], f"{book[1]} - {book[2]}") for book in self.db.get_all_books() if book[5] > 0]
        self.members = [(member[0], f"{member[1]} - {member[2]}") for member in self.db.get_all_members()]
        
        # Book selection
        self.book_input = QLineEdit()
        self.book_input.setPlaceholderText("Ketik ID buku atau cari...")
        
        # Member selection
        self.member_input = QLineEdit()
        self.member_input.setPlaceholderText("Ketik ID anggota atau cari...")
        
        # Dates
        self.loan_date = QDateEdit()
        self.loan_date.setDate(QDate.currentDate())
        self.loan_date.setCalendarPopup(True)
        
        self.due_date = QDateEdit()
        self.due_date.setDate(QDate.currentDate().addDays(14))
        self.due_date.setCalendarPopup(True)
        
        form_layout.addRow("ID Buku:", self.book_input)
        form_layout.addRow("ID Anggota:", self.member_input)
        form_layout.addRow("Tanggal Pinjam:", self.loan_date)
        form_layout.addRow("Tanggal Kembali:", self.due_date)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.save_loan)
        button_box.rejected.connect(self.reject)
        
        layout.addLayout(form_layout)
        layout.addWidget(button_box)
        self.setLayout(layout)

    def save_loan(self):
        try:
            book_id = int(self.book_input.text().strip())
            member_id = int(self.member_input.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Error", "ID Buku dan ID Anggota harus berupa angka!")
            return
        
        loan_date = self.loan_date.date().toString("yyyy-MM-dd")
        due_date = self.due_date.date().toString("yyyy-MM-dd")
        
        success, message = self.db.add_loan(book_id, member_id, loan_date, due_date)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", message)

class ReturnLoanDialog(QDialog):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Kembalikan Buku")
        self.setFixedSize(400, 150)
        
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.loan_id_input = QLineEdit()
        self.loan_id_input.setPlaceholderText("ID Peminjaman")
        
        self.return_date = QDateEdit()
        self.return_date.setDate(QDate.currentDate())
        self.return_date.setCalendarPopup(True)
        
        form_layout.addRow("ID Peminjaman:", self.loan_id_input)
        form_layout.addRow("Tanggal Kembali:", self.return_date)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.return_book)
        button_box.rejected.connect(self.reject)
        
        layout.addLayout(form_layout)
        layout.addWidget(button_box)
        self.setLayout(layout)

    def return_book(self):
        try:
            loan_id = int(self.loan_id_input.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Error", "ID Peminjaman harus berupa angka!")
            return
        
        return_date = self.return_date.date().toString("yyyy-MM-dd")
        
        success, message = self.db.return_loan(loan_id, return_date)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", message)

class MainWindow(QMainWindow):
    def __init__(self, user_data, db):
        super().__init__()
        self.user_data = user_data
        self.db = db
        self.setWindowTitle("Library Management System")
        self.setGeometry(100, 100, 1200, 800)
        self.init_ui()

    def init_ui(self):
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(240, 240, 240))
        palette.setColor(QPalette.Button, QColor(100, 149, 237))
        palette.setColor(QPalette.ButtonText, Qt.white)
        palette.setColor(QPalette.Text, Qt.black)
        palette.setColor(QPalette.Base, Qt.white)
        self.setPalette(palette)
        
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        
        toolbar = QToolBar("Main Toolbar")
        toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(Qt.TopToolBarArea, toolbar)
        
        add_book_action = QAction("Tambah Buku", self)
        add_book_action.triggered.connect(self.add_book)
        toolbar.addAction(add_book_action)
        
        delete_book_action = QAction("Hapus Buku", self)
        delete_book_action.triggered.connect(self.delete_book)
        toolbar.addAction(delete_book_action)
        
        add_member_action = QAction("Tambah Anggota", self)
        add_member_action.triggered.connect(self.add_member)
        toolbar.addAction(add_member_action)
        
        delete_member_action = QAction("Hapus Anggota", self)
        delete_member_action.triggered.connect(self.delete_member)
        toolbar.addAction(delete_member_action)
        
        add_loan_action = QAction("Peminjaman Baru", self)
        add_loan_action.triggered.connect(self.add_loan)
        toolbar.addAction(add_loan_action)
        
        return_loan_action = QAction("Kembalikan Buku", self)
        return_loan_action.triggered.connect(self.return_loan)
        toolbar.addAction(return_loan_action)
        
        export_action = QAction("Ekspor Laporan", self)
        export_action.triggered.connect(self.export_to_pdf)
        toolbar.addAction(export_action)
        
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        self.create_books_tab()
        self.create_members_tab()
        self.create_loans_tab()
        
        self.status_bar = self.statusBar()
        self.status_bar.showMessage(f"Selamat datang, {self.user_data[3]}!", 5000)

    def create_books_tab(self):
        books_tab = QWidget()
        self.tabs.addTab(books_tab, "Buku")
        
        layout = QVBoxLayout()
        books_tab.setLayout(layout)
        
        # Search section
        search_layout = QHBoxLayout()
        search_label = QLabel("Cari Buku:")
        self.book_search_input = QLineEdit()
        self.book_search_input.setPlaceholderText("Judul, Penulis, atau ISBN...")
        search_button = QPushButton("Cari")
        refresh_button = QPushButton("Refresh")
        
        search_button.clicked.connect(self.search_books)
        refresh_button.clicked.connect(self.load_books)
        
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.book_search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        layout.addLayout(search_layout)
        
        # Books table
        self.books_table = QTableWidget()
        self.books_table.setColumnCount(6)
        self.books_table.setHorizontalHeaderLabels(["ID", "Judul", "Penulis", "ISBN", "Total", "Tersedia"])
        self.books_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.books_table)
        
        self.load_books()

    def create_members_tab(self):
        members_tab = QWidget()
        self.tabs.addTab(members_tab, "Anggota")
        
        layout = QVBoxLayout()
        members_tab.setLayout(layout)
        
        # Search section
        search_layout = QHBoxLayout()
        search_label = QLabel("Cari Anggota:")
        self.member_search_input = QLineEdit()
        self.member_search_input.setPlaceholderText("Nama, Email, atau Telepon...")
        search_button = QPushButton("Cari")
        refresh_button = QPushButton("Refresh")
        
        search_button.clicked.connect(self.search_members)
        refresh_button.clicked.connect(self.load_members)
        
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.member_search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        layout.addLayout(search_layout)
        
        # Members table
        self.members_table = QTableWidget()
        self.members_table.setColumnCount(4)
        self.members_table.setHorizontalHeaderLabels(["ID", "Nama", "Email", "Telepon"])
        self.members_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.members_table)
        
        self.load_members()

    def create_loans_tab(self):
        loans_tab = QWidget()
        self.tabs.addTab(loans_tab, "Peminjaman")
        
        layout = QVBoxLayout()
        loans_tab.setLayout(layout)
        
        # Refresh button
        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.load_loans)
        layout.addWidget(refresh_button)
        
        # Loans table
        self.loans_table = QTableWidget()
        self.loans_table.setColumnCount(8)
        self.loans_table.setHorizontalHeaderLabels([
            "ID", "Judul Buku", "Nama Anggota", "Tgl Pinjam", 
            "Tgl Kembali", "Tgl Dikembalikan", "Status", "Denda"
        ])
        self.loans_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.loans_table)
        
        self.load_loans()

    def load_books(self):
        books = self.db.get_all_books()
        self.books_table.setRowCount(len(books))
        
        for row, book in enumerate(books):
            for col, value in enumerate(book):
                item = QTableWidgetItem(str(value))
                self.books_table.setItem(row, col, item)

    def load_members(self):
        members = self.db.get_all_members()
        self.members_table.setRowCount(len(members))
        
        for row, member in enumerate(members):
            for col, value in enumerate(member):
                item = QTableWidgetItem(str(value))
                self.members_table.setItem(row, col, item)

    def load_loans(self):
        loans = self.db.get_all_loans()
        self.loans_table.setRowCount(len(loans))
        
        for row, loan in enumerate(loans):
            for col, value in enumerate(loan):
                if col == 7 and value:  # Fine amount
                    item = QTableWidgetItem(f"Rp {value:,.0f}")
                else:
                    item = QTableWidgetItem(str(value) if value else "")
                self.loans_table.setItem(row, col, item)

    def search_books(self):
        keyword = self.book_search_input.text().strip()
        books = self.db.search_books(keyword)
        self.books_table.setRowCount(len(books))

        for row, book in enumerate(books):
            for col, value in enumerate(book):
                item = QTableWidgetItem(str(value))
                self.books_table.setItem(row, col, item)
                
    def search_members(self):
        keyword = self. member_search_input.text().strip()
        members = self.db.search_members(keyword)
        self.members_table.setRowCount(len(members))

        for row, member in enumerate(members):
            for col, value in enumerate(member):
                item = QTableWidgetItem(str(value))
                self.members_table.setItem(row, col, item)

    def add_book(self):
        if self.user_data[2] != 'admin':
            QMessageBox.warning(self, "Error", "Hanya admin yang dapat menambah buku!")
            return
        dialog = AddBookDialog(self.db)  
        if dialog.exec_():
            self.load_books()
            self.load_loans()
    
    def return_loan(self):
        dialog = ReturnLoanDialog(self.db)
        if dialog.exec_():
            self.load_books()
            self.load_loans()

    def delete_book(self):
        if self.user_data[1] != 'admin':
            QMessageBox.warning(self, "Error", "Hanya admin yang dapat menghapus buku!")
            return
        selected = self.books_table.currentRow()
        if selected == -1:
            QMessageBox.warning(self, "Error", "Pilih buku yang ingin di hapus!")
            return
        
        book_id = int(self.books_table.item(selected, 0).text())
        success, message = self.db.delete_book(book_id)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.load_books()
        else:
            QMessageBox.warning(self, "Error", message)

    def delete_member(self):
        if self.user_data[1] != 'admin':
            QMessageBox.warning(self, "Error", "Hanya admin yang dapat menghapus anggota!")
            return
        selected = self.members_table.currentRow()
        if selected == -1:
            QMessageBox.warning(self, "Error", "Pilih anggota yang ingin di hapus")
            return
        
        member_id = int(self.members_table.item(selected, 0).text())
        success, message = self.db.delete_member(member_id)
        if success:
            QMessageBox.information(self, "Sukses", message)
            self.load_members()
        else:
            QMessageBox.warning(self, "Error", message)

    def export_to_pdf(self):
        file_name = QFileDialog.getSaveFileName(self, "Simpan Laporan PDF", "", "PDF Files (*.pdf)")
        if not file_name:
            return
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        pdf.cell(200, 10, text="Laporan Sistem Manajemen Perpustakaan", ln=True, align='C')
        pdf.ln(10)

        pdf.set_font("Arial", "B", size=14)
        pdf.cell(200, 10, txt="Daftar Buku", ln=True)
        pdf.set_font("Arial", size=12)
        books = self.db.get_all_books()
        pdf.cell(20, 10, "ID", border=1)
        pdf.cell(60, 10, "Judul", border=1)
        pdf.cell(60, 10, "Penulis", border=1)
        pdf.cell(30, 10, "ISBN", border=1)
        pdf.cell(20, 10, "Total", border=1)
        pdf.cell(20, 10, "Tersedia", border=1)
        pdf.ln()

        for book in books:
            for item in book:
                pdf.cell(20 if book.index(item) in [0, 4, 5] else 60, 10, str(item), border=1)
            pdf.ln()

        pdf.ln(10)

        pdf.set_font("Arial", 'B', size=14)
        pdf.cell(200, 10, txt="Daftar Anggota", ln=True)
        pdf.set_font("Arial", size=12)
        pdf.cell(20, 10, "ID", border=1)
        pdf.cell(60, 10, "Nama", border=1)
        pdf.cell(60, 10, "Email", border=1)
        pdf.cell(40, 10, "Telepon", border=1)
        pdf.ln()

        members = self.db.get_all_members()
        for member in members:
            pdf.cell(20 if member.index(item) == 0 else 60 if member.index(item) in [1, 2] else 40, 10, str(item), border=1)
        pdf.ln()

        pdf.ln(10)

        pdf.set_font("Arial", 'B', size=14)
        pdf.cell(200, 10, txt="Daftar Peminjaman", ln=True)
        pdf.set_font("Arial", size=12)
        pdf.cell(20, 10, "ID", border=1)
        pdf.cell(50, 10, "Judul Buku", border=1)
        pdf.cell(40, 10, "Nama Anggota", border=1)
        pdf.cell(30, 10, "Tanggal Pinjam", border=1)
        pdf.cell(30, 10, "Tanggal Kembali", border=1)
        pdf.cell(30, 10, "Tanggal Dikembalikan", border=1)
        pdf.cell(20, 10, "Status", border=1)
        pdf.cell(20, 10, "Denda", border=1)
        pdf.ln()

        loans = self.db.get_all_loans()
        for loan in loans:
            for i, item in enumerate(loan):
                width = 20 if i in [0, 7] else 30 if i in [3, 4, 5, 6] else 50 if i == 1 else 40 
                text = f"Rp{item:,.0f}" if i == 7 and item else str(item) if item else ""
                pdf.cell(width, 10, text, border=1)
            pdf.ln()

        try:
            pdf.output(file_name)
            QMessageBox.information(self, "Sukses", f"Laporan telah diekspor ke {file_name}")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Gagal mengekspor laporan : {str(e)}")

def main():
    app = QApplication(sys.argv)
    db = DatabaseManager()

    login_dialog = LoginDialog(db)
    if login_dialog.exec_():
        window = MainWindow(login_dialog.user_data, db)
        window.show()
        sys.exit(app.exec_())

if __name__ == '__main__':
    main()