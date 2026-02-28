import tkinter as tk
from banco import criar_tabelas
from login import TelaLogin
from produtos import TelaProdutos
from caixa import CaixaPDV
from relatorio import gerar_relatorio_diario
from dashboard import Dashboard
from usuarios import TelaUsuarios
from backup import fazer_backup


def iniciar():

    criar_tabelas()

    janela = tk.Tk()
    janela.title("MercadoControl v1.0")
    janela.state("zoomed")
    janela.configure(bg="#111827")

    # ================= ABRIR SISTEMA APÓS LOGIN =================
    def abrir_sistema(usuario, nivel):

        # Limpar tela de login
        for widget in janela.winfo_children():
            widget.destroy()

        # ===== BARRA SUPERIOR =====
        topo = tk.Frame(janela, bg="#0f172a", height=60)
        topo.pack(fill="x")

        tk.Label(
            topo,
            text=f"MERCADOCONTROL | Usuário: {usuario} ({nivel})",
            bg="#0f172a",
            fg="white",
            font=("Segoe UI", 14, "bold"),
        ).pack(side="left", padx=20)

        # ===== BOTÃO PDV (TODOS) =====
        tk.Button(
            topo,
            text="🛒 PDV",
            bg="#16a34a",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            padx=10,
            command=lambda: CaixaPDV(janela),
        ).pack(side="right", padx=10, pady=10)

        # ===== ADMIN ONLY =====
        if nivel == "admin":

            tk.Button(
                topo,
                text="📊 Dashboard",
                bg="#9333ea",
                fg="white",
                font=("Segoe UI", 11, "bold"),
                padx=10,
                command=lambda: Dashboard(janela),
            ).pack(side="right", padx=10, pady=10)

            tk.Button(
                topo,
                text="📄 Relatório",
                bg="#2563eb",
                fg="white",
                font=("Segoe UI", 11, "bold"),
                padx=10,
                command=gerar_relatorio_diario,
            ).pack(side="right", padx=10, pady=10)

            tk.Button(
                topo,
                text="👥 Usuários",
                bg="#f59e0b",
                fg="white",
                font=("Segoe UI", 11, "bold"),
                padx=10,
                command=lambda: TelaUsuarios(janela),
            ).pack(side="right", padx=10, pady=10)

            tk.Button(
                topo, text="💾 Backup", bg="#0ea5e9", fg="white", command=fazer_backup
            ).pack(side="right", padx=10, pady=10)

        # ===== ÁREA PRINCIPAL =====
        TelaProdutos(janela, nivel)

    # ===== TELA DE LOGIN =====
    TelaLogin(janela, abrir_sistema)

    janela.mainloop()


if __name__ == "__main__":
    iniciar()
