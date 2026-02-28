import tkinter as tk
from tkinter import messagebox

from services.usuario_service import autenticar_usuario


class TelaLogin:

    def __init__(self, master, on_success):

        self.master = master
        self.on_success = on_success

        self.frame = tk.Frame(master, bg="#111827")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="MERCADOCONTROL",
            font=("Segoe UI", 26, "bold"),
            bg="#111827",
            fg="white",
        ).pack(pady=60)

        # Usuário
        tk.Label(
            self.frame, text="Usuário", font=("Segoe UI", 12), bg="#111827", fg="white"
        ).pack()

        self.entry_usuario = tk.Entry(self.frame, font=("Segoe UI", 14), width=25)
        self.entry_usuario.pack(pady=10)

        # Senha
        tk.Label(
            self.frame, text="Senha", font=("Segoe UI", 12), bg="#111827", fg="white"
        ).pack()

        self.entry_senha = tk.Entry(
            self.frame, font=("Segoe UI", 14), show="*", width=25
        )
        self.entry_senha.pack(pady=10)

        tk.Button(
            self.frame,
            text="Entrar",
            font=("Segoe UI", 14, "bold"),
            bg="#16a34a",
            fg="white",
            width=15,
            command=self.autenticar,
        ).pack(pady=30)

        self.master.bind("<Return>", lambda e: self.autenticar())

    def autenticar(self):

        usuario = self.entry_usuario.get().strip()
        senha = self.entry_senha.get().strip()

        resultado = autenticar_usuario(usuario, senha)

        if resultado:
            _, usuario, nivel = resultado
            self.frame.destroy()
            self.on_success(usuario, nivel)
        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos")
