import tkinter as tk
from banco import cursor
from datetime import datetime


class Dashboard:

    def __init__(self, master):

        self.janela = tk.Toplevel(master)
        self.janela.title("Dashboard")
        self.janela.geometry("500x400")
        self.janela.configure(bg="#111827")

        tk.Label(
            self.janela,
            text="DASHBOARD",
            font=("Segoe UI", 18, "bold"),
            bg="#111827",
            fg="white",
        ).pack(pady=20)

        self.mostrar_resumo()

    def mostrar_resumo(self):

        hoje = datetime.now().strftime("%d/%m/%Y")

        cursor.execute("SELECT SUM(total) FROM vendas WHERE data LIKE ?", (f"{hoje}%",))
        total = cursor.fetchone()[0] or 0

        cursor.execute("SELECT COUNT(*) FROM produtos WHERE estoque <= 5")
        baixo_estoque = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM produtos")
        total_produtos = cursor.fetchone()[0]

        tk.Label(
            self.janela,
            text=f"Vendas Hoje: R$ {total:.2f}",
            font=("Segoe UI", 12),
            bg="#111827",
            fg="white",
        ).pack(pady=5)

        tk.Label(
            self.janela,
            text=f"Produtos cadastrados: {total_produtos}",
            font=("Segoe UI", 12),
            bg="#111827",
            fg="white",
        ).pack(pady=5)

        tk.Label(
            self.janela,
            text=f"Estoque baixo (≤5): {baixo_estoque}",
            font=("Segoe UI", 12),
            bg="#111827",
            fg="orange",
        ).pack(pady=5)
