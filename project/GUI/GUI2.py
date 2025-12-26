import tkinter as tk
from tkinter import messagebox

class BankApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Bank Sederhana")
        self.root.geometry("400x300")

        self.accounts = {
            "123456" : {"pin" : "123", "saldo" : "100000", "nama" : "malik"},
            "654321" : {"pin" : "456", "saldo" : "100000", "nama" : "rayan"},
        }

        self.current_account = None