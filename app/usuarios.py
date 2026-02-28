import tkinter as tk
from tkinter import ttk, messagebox

from services.usuario_service import criar_usuario, listar_usuarios, deletar_usuario

from domain.usuario_rules import validar_usuario_completo


class TelaUsuarios:

    def __init__(self, master, usuario_logado, nivel_logado):

        self.master = master
        self.usuario_logado = usuario_logado
        self.nivel_logado = nivel_logado

        self.frame = tk.Frame(master, bg="#111827")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Gerenciamento de Usuários",
            font=("Segoe UI", 20, "bold"),
            bg="#111827",
            fg="white",
        ).pack(pady=15)

        if self.nivel_logado != "admin":
            tk.Label(
                self.frame,
                text="Acesso permitido apenas para administradores.",
                bg="#111827",
                fg="red",
                font=("Segoe UI", 12),
            ).pack()
            return

        self.criar_formulario()
        self.criar_tabela()
        self.listar()

    # ================= FORMULÁRIO =================
    def criar_formulario(self):

        form = tk.LabelFrame(
            self.frame,
            text="Novo Usuário",
            font=("Segoe UI", 10, "bold"),
            padx=15,
            pady=15,
            bg="#1f2937",
            fg="white",
        )
        form.pack(padx=20, pady=10, fill="x")

        tk.Label(form, text="Usuário:", bg="#1f2937", fg="white").grid(
            row=0, column=0, sticky="w"
        )
        self.entry_usuario = tk.Entry(form, font=("Segoe UI", 12), width=25)
        self.entry_usuario.grid(row=0, column=1, pady=5)

        tk.Label(form, text="Senha:", bg="#1f2937", fg="white").grid(
            row=1, column=0, sticky="w"
        )
        self.entry_senha = tk.Entry(form, font=("Segoe UI", 12), width=25, show="*")
        self.entry_senha.grid(row=1, column=1, pady=5)

        tk.Label(form, text="Nível:", bg="#1f2937", fg="white").grid(
            row=2, column=0, sticky="w"
        )

        self.combo_nivel = ttk.Combobox(
            form, values=["admin", "operador"], state="readonly", width=22
        )
        self.combo_nivel.grid(row=2, column=1, pady=5)
        self.combo_nivel.current(1)

        tk.Button(
            form,
            text="Cadastrar",
            bg="#16a34a",
            fg="white",
            width=12,
            command=self.cadastrar,
        ).grid(row=3, column=0, pady=10)

        tk.Button(
            form,
            text="Excluir",
            bg="#dc2626",
            fg="white",
            width=12,
            command=self.excluir,
        ).grid(row=3, column=1)

    # ================= TABELA =================
    def criar_tabela(self):

        colunas = ("ID", "Usuário", "Nível")

        self.tree = ttk.Treeview(self.frame, columns=colunas, show="headings", height=8)

        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=150)

        self.tree.pack(padx=20, pady=10, fill="both", expand=True)

    # ================= CADASTRAR =================
    def cadastrar(self):

        usuario = self.entry_usuario.get().strip()
        senha = self.entry_senha.get().strip()
        nivel = self.combo_nivel.get()

        # 🔒 REGRA DE NEGÓCIO
        valido, erro = validar_usuario_completo(usuario, senha, nivel)

        if not valido:
            messagebox.showerror("Erro", erro)
            return

        criar_usuario(usuario, senha, nivel)

        messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso")

        self.entry_usuario.delete(0, tk.END)
        self.entry_senha.delete(0, tk.END)
        self.combo_nivel.current(1)

        self.listar()

    # ================= EXCLUIR =================
    def excluir(self):

        selecionado = self.tree.selection()

        if not selecionado:
            return

        valores = self.tree.item(selecionado)["values"]
        usuario_id, usuario_nome, nivel = valores

        # 🔒 Regra: não excluir admin principal
        if usuario_nome == "admin":
            messagebox.showerror("Erro", "Admin principal não pode ser removido")
            return

        # 🔒 Regra: usuário não pode excluir a si mesmo
        if usuario_nome == self.usuario_logado:
            messagebox.showerror("Erro", "Você não pode excluir seu próprio usuário")
            return

        deletar_usuario(usuario_id)

        messagebox.showinfo("Sucesso", "Usuário excluído")

        self.listar()

    # ================= LISTAR =================
    def listar(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        usuarios = listar_usuarios()

        for usuario in usuarios:
            self.tree.insert("", tk.END, values=usuario)
