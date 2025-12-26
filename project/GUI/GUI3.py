import tkinter as tk
from tkinter import messagebox, ttk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import json
import os
from datetime import datetime
import hashlib
from tkinter import simpledialog
import csv
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class EnhancedBankSystem:
    def __init__(self):
        self.accounts = {}
        self.current_user = None
        self.load_data()

    def hash_pin(self, pin):
        """Hash PIN untuk keamanan"""
        return hashlib.sha256(pin.encode()).hexdigest()
    
    def load_data(self):
        """Memuat data dari file"""
        if os.path.exists('bank_data.json'):
            try:
                with open('bank_data.json', 'r') as f:
                    data = json.load(f)
                    self.accounts = data.get('accounts', {})
            except Exception as e:
                print(f"Error loading data: {e}")
                self.accounts = {}

    def save_data(self):
        """Menyimpan data ke file"""
        data = {
            'accounts': self.accounts,
            'last_update': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        with open('bank_data.json', 'w') as f:
            json.dump(data, f, indent=4)

    def create_account(self, name, pin, initial_balance=0, account_type="Regular"):
        if not name.strip() or any(c in name for c in "!@#$%^&*()"):
            return False, "Nama tidak boleh kosong atau mengandung karakter khusus"
        if name in self.accounts:
            return False, "Nama sudah digunakan"
        if len(pin) != 4 or not pin.isdigit():
            return False, "PIN harus 4 digit angka"
        
        account_number = f"{len(self.accounts)}{datetime.now().strftime('%m%d%H%M')[-4:]}"
        hashed_pin = self.hash_pin(pin)

        self.accounts[name] = {
            'account_number': account_number,
            'pin': hashed_pin,
            'balance': float(initial_balance),
            'account_type': account_type,
            'transactions': [],
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'loan_amount': 0,
            'loan_interest': 0,
            'is_locked': False,
            'login_attempts': 0
        }
        self.save_data()
        return True, f"Akun berhasil dibuat. Nomor akun: {account_number}"
    
    def login(self, name, pin):
        if name not in self.accounts:
            return False, "Nama tidak ditemukan"
        if self.accounts[name]['is_locked']:
            return False, "Akun terkunci. Silakan hubungi layanan pelanggan."
        
        hashed_pin = self.hash_pin(pin)
        if self.accounts[name]['pin'] == hashed_pin:
            self.current_user = name
            self.accounts[name]['login_attempts'] = 0
            self.save_data()
            return True, "Login berhasil"
        else:
            self.accounts[name]['login_attempts'] += 1
            if self.accounts[name]['login_attempts'] >= 3:
                self.accounts[name]['is_locked'] = True
                self.save_data()
                return False, "Akun terkunci setelah 3 percobaan gagal."
            return False, "PIN salah"
        
    def unlock_account(self, name):
        if name in self.accounts:
            self.accounts[name]['is_locked'] = False
            self.accounts[name]['login_attempts'] = 0
            self.save_data()
            return True, "Akun berhasil dibuka"
        return False, "Akun tidak ditemukan"
    
    def logout(self):
        self.current_user = None

    def deposit(self, amount):
        if not self.current_user or amount <= 0:
            return False, "Jumlah tidak valid"
        self.accounts[self.current_user]['balance'] += amount
        transaction = {
            'type': 'deposit',
            'amount': amount,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'balance_after': self.accounts[self.current_user]['balance']
        }
        self.accounts[self.current_user]['transactions'].append(transaction)
        self.save_data()
        return True, f"Deposit berhasil. Saldo baru: Rp{self.accounts[self.current_user]['balance']:,.2f}"
    
    def withdraw(self, amount):
        if not self.current_user or amount <= 0:
            return False, "Jumlah tidak valid"
        if self.accounts[self.current_user]['balance'] < amount:
            return False, "Saldo tidak cukup"
        self.accounts[self.current_user]['balance'] -= amount
        transaction = {
            'type': 'withdraw',
            'amount': amount,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'balance_after': self.accounts[self.current_user]['balance']
        }
        self.accounts[self.current_user]['transactions'].append(transaction)
        self.save_data()
        return True, f"Penarikan berhasil. Saldo baru: Rp{self.accounts[self.current_user]['balance']:,.2f}"
    
    def transfer(self, target_name, amount, description=""):
        if not self.current_user or amount <= 0:
            return False, "Jumlah tidak valid"
        if self.current_user == target_name:
            return False, "Tidak bisa transfer ke diri sendiri"
        if target_name not in self.accounts:
            return False, "Nama tujuan tidak ditemukan"
        if self.accounts[self.current_user]['balance'] < amount:
            return False, "Saldo tidak cukup"
        
        self.accounts[self.current_user]['balance'] -= amount
        self.accounts[target_name]['balance'] += amount

        sender_transaction = {
            'type': 'transfer_out',
            'amount': amount,
            'target': target_name,
            'description': description,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'balance_after': self.accounts[self.current_user]['balance']
        }
        self.accounts[self.current_user]['transactions'].append(sender_transaction)

        receiver_transaction = {
            'type': 'transfer_in',
            'amount': amount,
            'from': self.current_user,
            'description': description,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'balance_after': self.accounts[target_name]['balance']
        }
        self.accounts[target_name]['transactions'].append(receiver_transaction)

        self.save_data()
        return True, f"Transfer berhasil ke {target_name}"
    
    def apply_loan(self, amount, duration_months):
        if not self.current_user or amount <= 0 or duration_months <= 0:
            return False, "Input tidak valid"
        account_type = self.accounts[self.current_user]['account_type']
        if account_type == "Premium":
            interest_rate = 0.08
        elif account_type == "Business":
            interest_rate = 0.07
        else:
            interest_rate = 0.10

        total_interest = amount * interest_rate * (duration_months / 12)
        total_payment = amount + total_interest

        if self.accounts[self.current_user]['loan_amount'] > 0:
            return False, "Anda sudah memiliki pinjaman aktif"

        self.accounts[self.current_user]['loan_amount'] = total_payment
        self.accounts[self.current_user]['loan_interest'] = total_interest
        self.accounts[self.current_user]['balance'] += amount

        transaction = {
            'type': 'loan',
            'amount': amount,
            'total_payment': total_payment,
            'duration': duration_months,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'balance_after': self.accounts[self.current_user]['balance']
        }
        self.accounts[self.current_user]['transactions'].append(transaction)
        self.save_data()
        return True, (f"Pinjaman disetujui. Jumlah diterima: Rp{amount:,.2f},\n" 
                      f"Total pengembalian: Rp{total_payment:,.2f} dalam {duration_months} bulan\n"
                      f"Bunga: {interest_rate*100:.1f}%")
    
    def pay_loan(self, amount):
        if not self.current_user or amount <= 0:
            return False, "Jumlah tidak valid"
        if self.accounts[self.current_user]['loan_amount'] <= 0:
            return False, "Anda tidak memiliki pinjaman"
        if self.accounts[self.current_user]['balance'] < amount:
            return False, "Saldo tidak cukup untuk pembayaran"
        
        self.accounts[self.current_user]['loan_amount'] -= amount
        self.accounts[self.current_user]['balance'] -= amount

        transaction = {
            'type': 'loan_payment',
            'amount': amount,
            'remaining_loan': self.accounts[self.current_user]['loan_amount'],
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'balance_after': self.accounts[self.current_user]['balance']
        }
        self.accounts[self.current_user]['transactions'].append(transaction)
        self.save_data()

        if self.accounts[self.current_user]['loan_amount'] <= 0:
            return True, "Pinjaman telah dilunasi!"
        return True, f"Pembayaran pinjaman berhasil. Sisa pinjaman: Rp{self.accounts[self.current_user]['loan_amount']:,.2f}"
    
    def get_balance(self):
        if self.current_user:
            return self.accounts[self.current_user]['balance']
        return 0
    
    def get_account_info(self):
        if self.current_user:
            return self.accounts[self.current_user]
        return None
    
    def get_transactions(self, limit=10, transaction_type=None, date_from=None, date_to=None):
        if not self.current_user:
            return []
        transactions = self.accounts[self.current_user]['transactions']
        if transaction_type:
            transactions = [tx for tx in transactions if tx['type'] == transaction_type]
        if date_from:
            transactions = [tx for tx in transactions if tx['date'] >= date_from]
        if date_to:
            transactions = [tx for tx in transactions if tx['date'] <= date_to]
        return transactions[-limit:] if limit else transactions
    
    def change_pin(self, old_pin, new_pin):
        if not self.current_user:
            return False, "Anda belum login"
        if len(new_pin) != 4 or not new_pin.isdigit():
            return False, "PIN baru harus 4 digit angka"
        hashed_old_pin = self.hash_pin(old_pin)
        if self.accounts[self.current_user]['pin'] != hashed_old_pin:
            return False, "PIN lama salah"
        
        self.accounts[self.current_user]['pin'] = self.hash_pin(new_pin)
        self.save_data()
        return True, "PIN berhasil diubah"
    
    def get_all_accounts(self):
        """Admin function to get all accounts"""
        return self.accounts

class EnhancedBankApp:
    def __init__(self, root):
        self.bank = EnhancedBankSystem()
        self.root = root
        self.root.title("Sistem Perbankan Modern")
        self.root.geometry("900x700")
        self.style = ttk.Style()
        self.style.theme_use("flatly")  # Tema modern dari ttkbootstrap

        self.create_login_frame()

    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Selamat Datang di Sistem Perbankan", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=20)

        ttk.Label(self.frame, text="Nama:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.name_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.name_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="PIN:", font=('Arial', 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.pin_entry = ttk.Entry(self.frame, show="*", style='primary.TEntry')
        self.pin_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        login_button = ttk.Button(self.frame, text="Login", style='primary.TButton', command=self.handle_login)
        login_button.grid(row=3, column=0, columnspan=2, pady=15)

        create_account_button = ttk.Button(self.frame, text="Buat Akun Baru", style='success.TButton', command=self.create_account_frame)
        create_account_button.grid(row=4, column=0, columnspan=2, pady=15)

        admin_button = ttk.Button(self.frame, text="Login Admin", style='info.TButton', command=self.admin_login)
        admin_button.grid(row=5, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(6, weight=1)

    def admin_login(self):
        password = simpledialog.askstring("Login Admin", "Masukkan password admin:", show='*')
        if password == "admin123":
            self.show_admin_panel()
        else:
            messagebox.showerror("Error", "Password admin salah")

    def show_admin_panel(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="20")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Panel Admin", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        columns = ("Nama", "Nomor Akun", "Jenis", "Saldo", "Pinjaman", "Status")
        self.tree = ttk.Treeview(self.frame, columns=columns, show="headings", style='primary.Treeview')

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor='center')

        accounts = self.bank.get_all_accounts()
        for name, data in accounts.items():
            status = "Terkunci" if data.get('is_locked', False) else "Aktif"
            self.tree.insert("", tk.END, values=(
                name,
                data['account_number'],
                data['account_type'],
                f"Rp{data['balance']:,.2f}",
                f"Rp{data['loan_amount']:,.2f}",
                status
            ))

        self.tree.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=10)

        unlock_button = ttk.Button(self.frame, text="Buka Akun", style='success.TButton', command=self.admin_unlock_account)
        unlock_button.grid(row=2, column=0, pady=5, sticky="ew")

        back_button = ttk.Button(self.frame, text="Kembali ke Login", style='secondary.TButton', command=self.create_login_frame)
        back_button.grid(row=2, column=1, pady=5, sticky="ew")

        self.frame.columnconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(1, weight=1)

    def admin_unlock_account(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Pilih akun terlebih dahulu")
            return
        
        item = self.tree.item(selected_item[0])
        account_name = item['values'][0]

        success, message = self.bank.unlock_account(account_name)
        if success:
            messagebox.showinfo("Sukses", message)
            self.show_admin_panel()
        else:
            messagebox.showerror("Error", message)

    def handle_login(self):
        name = self.name_entry.get()
        pin = self.pin_entry.get()
        if not name or not pin:
            messagebox.showerror("Error", "Nama dan PIN harus diisi")
            return
        success, message = self.bank.login(name, pin)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def create_account_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Buat Akun Baru", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, columnspan=2, pady=20)

        ttk.Label(self.frame, text="Nama:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.new_name_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.new_name_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="PIN (4 digit):", font=('Arial', 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.new_pin_entry = ttk.Entry(self.frame, show="*", style='primary.TEntry')
        self.new_pin_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="Saldo Awal:", font=('Arial', 12)).grid(row=3, column=0, padx=10, pady=10, sticky="e")
        self.initial_balance_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.initial_balance_entry.grid(row=3, column=1, pady=10, sticky="ew")

        ttk.Label(self.frame, text="Jenis Akun:", font=('Arial', 12)).grid(row=4, column=0, padx=10, pady=10, sticky="e")
        self.account_type_combobox = ttk.Combobox(self.frame, values=["Regular", "Premium", "Business"], style='primary.TCombobox')
        self.account_type_combobox.grid(row=4, column=1, padx=10, pady=10, sticky="ew")
        self.account_type_combobox.set("Regular")

        create_button = ttk.Button(self.frame, text="Buat Akun", style='success.TButton', command=self.handle_create_account)
        create_button.grid(row=5, column=0, columnspan=2, pady=15)

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_login_frame)
        back_button.grid(row=6, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(7, weight=1)

    def handle_create_account(self):
        name = self.new_name_entry.get()
        pin = self.new_pin_entry.get()
        balance = self.initial_balance_entry.get()
        account_type = self.account_type_combobox.get()

        if not name or not pin:
            messagebox.showerror("Error", "Nama dan PIN harus diisi")
            return
        try:
            balance = float(balance) if balance else 0
        except ValueError:
            messagebox.showerror("Error", "Saldo harus berupa angka")
            return
        
        success, message = self.bank.create_account(name, pin, balance, account_type)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_login_frame()
        else:
            messagebox.showerror("Error", message)

    def create_main_menu(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="20")
        self.frame.pack(expand=True, fill=tk.BOTH)

        account_info = self.bank.get_account_info()

        header_frame = ttk.Frame(self.frame)
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=10)

        ttk.Label(header_frame, text=f"Selamat datang, {self.bank.current_user}", style='primary.TLabel', font=('Arial', 14, 'bold')).pack(side=tk.LEFT)
        ttk.Label(header_frame, text=f"Saldo: Rp{account_info['balance']:,.2f}", style='success.TLabel', font=('Arial', 14, 'bold')).pack(side=tk.RIGHT)

        info_frame = ttk.LabelFrame(self.frame, text="Informasi Akun", padding=10, style='primary.TLabelframe')
        info_frame.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

        info_text = (f"Nomor Akun: {account_info['account_number']}\n"
                     f"Jenis Akun: {account_info['account_type']}\n"
                     f"Pinjaman: Rp{account_info['loan_amount']:,.2f}")
        ttk.Label(info_frame, text=info_text, font=('Arial', 11)).pack()

        buttons_frame = ttk.Frame(self.frame)
        buttons_frame.grid(row=2, column=0, columnspan=2, sticky="nsew", pady=20)

        buttons = [
            ("Deposit", self.create_deposit_frame, 'success.TButton'),
            ("Tarik Tunai", self.create_withdraw_frame, 'success.TButton'),
            ("Transfer", self.create_transfer_frame, 'success.TButton'),
            ("Pinjaman", self.create_loan_frame, 'success.TButton'),
            ("Riwayat Transaksi", self.show_transaction, 'info.TButton'),
            ("Grafik Saldo", self.show_balance_graph, 'info.TButton'),
            ("Ganti PIN", self.create_change_pin_frame, 'warning.TButton'),
            ("Logout", self.handle_logout, 'danger.TButton')
        ]

        for i, (text, command, style) in enumerate(buttons):
            btn = ttk.Button(buttons_frame, text=text, style=style, command=command)
            btn.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="ew")

        self.frame.columnconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(2, weight=1)
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)

    def create_deposit_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Deposit", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=20)
        ttk.Label(self.frame, text="Jumlah:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.deposit_amount_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.deposit_amount_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        deposit_button = ttk.Button(self.frame, text="Deposit", style='success.TButton', command=self.handle_deposit)
        deposit_button.grid(row=2, column=0, columnspan=2, pady=15)

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=3, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(4, weight=1)

    def handle_deposit(self):
        amount = self.deposit_amount_entry.get()
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Jumlah harus berupa angka positif")
            return
        success, message = self.bank.deposit(amount)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def create_withdraw_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Tarik Tunai", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=20)
        ttk.Label(self.frame, text="Jumlah:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.withdraw_amount_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.withdraw_amount_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        withdraw_button = ttk.Button(self.frame, text="Tarik", style='success.TButton', command=self.handle_withdraw)
        withdraw_button.grid(row=2, column=0, columnspan=2, pady=15)

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=3, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(4, weight=1)

    def handle_withdraw(self):
        amount = self.withdraw_amount_entry.get()
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Jumlah harus berupa angka positif")
            return
        success, message = self.bank.withdraw(amount)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def create_transfer_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Transfer", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=20)
        ttk.Label(self.frame, text="Tujuan:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.transfer_target_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.transfer_target_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="Jumlah:", font=('Arial', 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.transfer_amount_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.transfer_amount_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="Deskripsi (opsional):", font=('Arial', 12)).grid(row=3, column=0, padx=10, pady=10, sticky="e")
        self.transfer_desc_entry = ttk.Entry(self.frame, style='primary.TEntry')
        self.transfer_desc_entry.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

        transfer_button = ttk.Button(self.frame, text="Transfer", style='success.TButton', command=self.handle_transfer)
        transfer_button.grid(row=4, column=0, columnspan=2, pady=15)

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=5, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(6, weight=1)

    def handle_transfer(self):
        target = self.transfer_target_entry.get()
        amount = self.transfer_amount_entry.get()
        description = self.transfer_desc_entry.get()

        if not target or not amount:
            messagebox.showerror("Error", "Nama tujuan dan jumlah harus diisi")
            return
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Jumlah harus berupa angka positif")
            return
        success, message = self.bank.transfer(target, amount, description)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def create_loan_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Pinjaman", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=20)

        account_info = self.bank.get_account_info()
        if account_info['loan_amount'] > 0:
            ttk.Label(self.frame, text=f"Anda memiliki pinjaman: Rp{account_info['loan_amount']:,.2f}", font=('Arial', 12)).grid(row=1, column=0, columnspan=2)
            ttk.Label(self.frame, text="Jumlah Pembayaran:", font=('Arial', 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
            self.loan_payment_entry = ttk.Entry(self.frame, style='primary.TEntry')
            self.loan_payment_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

            pay_button = ttk.Button(self.frame, text="Bayar", style='success.TButton', command=self.handle_loan_payment)
            pay_button.grid(row=3, column=0, columnspan=2, pady=15)
        else:
            ttk.Label(self.frame, text="Jumlah Pinjaman:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
            self.loan_amount_entry = ttk.Entry(self.frame, style='primary.TEntry')
            self.loan_amount_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

            ttk.Label(self.frame, text="Durasi (bulan):", font=('Arial', 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
            self.loan_duration_entry = ttk.Entry(self.frame, style='primary.TEntry')
            self.loan_duration_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

            apply_button = ttk.Button(self.frame, text="Ajukan Pinjaman", style='success.TButton', command=self.handle_loan_application)
            apply_button.grid(row=3, column=0, columnspan=2, pady=15)

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=4, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(5, weight=1)

    def handle_loan_application(self):
        amount = self.loan_amount_entry.get()
        duration = self.loan_duration_entry.get()
        if not amount or not duration:
            messagebox.showerror("Error", "Jumlah dan durasi harus diisi")
            return
        try:
            amount = float(amount)
            duration = int(duration)
            if amount <= 0 or duration <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Jumlah dan durasi harus berupa angka positif")
            return
        success, message = self.bank.apply_loan(amount, duration)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def handle_loan_payment(self):
        amount = self.loan_payment_entry.get()
        if not amount:
            messagebox.showerror("Error", "Jumlah harus diisi")
            return
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Jumlah harus berupa angka positif")
            return
        success, message = self.bank.pay_loan(amount)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def create_change_pin_frame(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="30")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Ganti PIN", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=20)
        ttk.Label(self.frame, text="PIN Lama:", font=('Arial', 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.old_pin_entry = ttk.Entry(self.frame, show="*", style='primary.TEntry')
        self.old_pin_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="PIN Baru:", font=('Arial', 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.new_pin_entry = ttk.Entry(self.frame, show="*", style='primary.TEntry')
        self.new_pin_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        ttk.Label(self.frame, text="Konfirmasi PIN Baru:", font=('Arial', 12)).grid(row=3, column=0, padx=10, pady=10, sticky="e")
        self.confirm_pin_entry = ttk.Entry(self.frame, show="*", style='primary.TEntry')
        self.confirm_pin_entry.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

        change_button = ttk.Button(self.frame, text="Ganti PIN", style='success.TButton', command=self.handle_change_pin)
        change_button.grid(row=4, column=0, columnspan=2, pady=15)

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=5, column=0, columnspan=2, pady=15)

        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(6, weight=1)

    def handle_change_pin(self):
        old_pin = self.old_pin_entry.get()
        new_pin = self.new_pin_entry.get()
        confirm_pin = self.confirm_pin_entry.get()

        if not old_pin or not new_pin or not confirm_pin:
            messagebox.showerror("Error", "Semua kolom harus diisi")
            return
        if new_pin != confirm_pin:
            messagebox.showerror("Error", "PIN baru dan konfirmasi tidak cocok")
            return
        success, message = self.bank.change_pin(old_pin, new_pin)
        if success:
            messagebox.showinfo("Sukses", message, icon='info')
            self.create_main_menu()
        else:
            messagebox.showerror("Error", message)

    def show_transaction(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="20")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Riwayat Transaksi", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, columnspan=3, pady=10)

        # Filter frame
        filter_frame = ttk.LabelFrame(self.frame, text="Filter Transaksi", padding=10, style='primary.TLabelframe')
        filter_frame.grid(row=1, column=0, columnspan=3, sticky="ew", padx=10, pady=10)

        ttk.Label(filter_frame, text="Jenis Transaksi:", font=('Arial', 11)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.transaction_type = ttk.Combobox(filter_frame, values=["Semua", "deposit", "withdraw", "transfer_in", "transfer_out", "loan", "loan_payment"], style='primary.TCombobox')
        self.transaction_type.grid(row=0, column=1, padx=5, pady=5)
        self.transaction_type.set("Semua")

        ttk.Button(filter_frame, text="Terapkan Filter", style='success.TButton', command=self.update_transaction_table).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(filter_frame, text="Ekspor ke CSV", style='info.TButton', command=self.export_transactions).grid(row=0, column=3, padx=5, pady=5)

        # Transaction table
        self.transaction_frame = ttk.Frame(self.frame)
        self.transaction_frame.grid(row=2, column=0, columnspan=3, sticky="nsew")

        columns = ("Tanggal", "Jenis", "Jumlah", "Detail", "Saldo Akhir")
        self.tree = ttk.Treeview(self.transaction_frame, columns=columns, show="headings", style='primary.Treeview')
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor='center')
        self.tree.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(self.transaction_frame, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.update_transaction_table()

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=3, column=0, columnspan=3, pady=15)

        self.frame.columnconfigure(0, weight=1)
        self.frame.rowconfigure(2, weight=1)
        self.transaction_frame.columnconfigure(0, weight=1)
        self.transaction_frame.rowconfigure(0, weight=1)

    def update_transaction_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        transaction_type = self.transaction_type.get() if self.transaction_type.get() != "Semua" else None
        transactions = self.bank.get_transactions(limit=50, transaction_type=transaction_type)

        for tx in reversed(transactions):
            details = ""
            if tx['type'] in ['transfer_out', 'transfer_in']:
                target = tx.get('target', tx.get('from', ''))
                details = f"{'Ke' if tx['type'] == 'transfer_out' else 'Dari'}: {target}"
                if tx.get('description'):
                    details += f", Catatan: {tx['description']}"
            elif tx['type'] == 'loan':
                details = f"Durasi: {tx['duration']} bulan, Total: Rp{tx['total_payment']:,.2f}"
            elif tx['type'] == 'loan_payment':
                details = f"Sisa: Rp{tx['remaining_loan']:,.2f}"
            
            self.tree.insert("", tk.END, values=(
                tx['date'],
                tx['type'].upper(),
                f"Rp{tx['amount']:,.2f}",
                details,
                f"Rp{tx['balance_after']:,.2f}"
            ))

    def export_transactions(self):
        transactions = self.bank.get_transactions()
        if not transactions:
            messagebox.showinfo("Info", "Tidak ada transaksi untuk diekspor")
            return
        with open(f"transactions_{self.bank.current_user}.csv", 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Tanggal", "Jenis", "Jumlah", "Detail", "Saldo Akhir"])
            for tx in transactions:
                details = ""
                if tx['type'] in ['transfer_out', 'transfer_in']:
                    target = tx.get('target', tx.get('from', ''))
                    details = f"{'Ke' if tx['type'] == 'transfer_out' else 'Dari'}: {target}"
                    if tx.get('description'):
                        details += f", Catatan: {tx['description']}"
                elif tx['type'] == 'loan':
                    details = f"Durasi: {tx['duration']} bulan, Total: Rp{tx['total_payment']:,.2f}"
                elif tx['type'] == 'loan_payment':
                    details = f"Sisa: Rp{tx['remaining_loan']:,.2f}"
                writer.writerow([
                    tx['date'],
                    tx['type'].upper(),
                    f"Rp{tx['amount']:,.2f}",
                    details,
                    f"Rp{tx['balance_after']:,.2f}"
                ])
        messagebox.showinfo("Sukses", "Riwayat transaksi telah diekspor ke CSV")

    def show_balance_graph(self):
        self.clear_frame()
        self.frame = ttk.Frame(self.root, padding="20")
        self.frame.pack(expand=True, fill=tk.BOTH)

        ttk.Label(self.frame, text="Grafik Saldo", style='primary.TLabel', font=('Arial', 16, 'bold')).grid(row=0, column=0, pady=10)

        transactions = self.bank.get_transactions()
        if not transactions:
            ttk.Label(self.frame, text="Tidak ada transaksi untuk ditampilkan").grid(row=1, column=0)
        else:
            dates = [tx['date'] for tx in transactions]
            balances = [tx['balance_after'] for tx in transactions]

            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(dates, balances, marker='o', color='#007bff')
            ax.set_title("Perubahan Saldo", fontsize=14)
            ax.set_xlabel("Tanggal", fontsize=12)
            ax.set_ylabel("Saldo (Rp)", fontsize=12)
            ax.grid(True)
            plt.xticks(rotation=45)
            plt.tight_layout()

            canvas = FigureCanvasTkAgg(fig, master=self.frame)
            canvas.draw()
            canvas.get_tk_widget().grid(row=1, column=0, sticky="nsew")

        back_button = ttk.Button(self.frame, text="Kembali", style='secondary.TButton', command=self.create_main_menu)
        back_button.grid(row=2, column=0, pady=15)

        self.frame.columnconfigure(0, weight=1)
        self.frame.rowconfigure(1, weight=1)

    def handle_logout(self):
        self.bank.logout()
        self.create_login_frame()

if __name__ == "__main__":
    root = tk.Tk()
    app = EnhancedBankApp(root)
    root.mainloop()
