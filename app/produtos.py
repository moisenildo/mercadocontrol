import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
import random

from services.produto_service import (
    criar_produto,
    listar_produtos,
    atualizar_produto,
    deletar_produto,
)

from domain.produto_rules import validar_produto_completo


class TelaProdutos:

    def __init__(self, master, nivel):

        self.master = master
        self.nivel = nivel

        self.frame = tk.Frame(master, bg="#111827")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Cadastro de Produtos",
            font=("Segoe UI", 20, "bold"),
            bg="#111827",
            fg="white",
        ).pack(pady=15)

        self.criar_formulario()
        self.criar_tabela()
        self.listar()

    # ================= FORMULÁRIO =================
    def criar_formulario(self):

        form = tk.LabelFrame(
            self.frame,
            text="Informações do Produto",
            font=("Segoe UI", 10, "bold"),
            padx=15,
            pady=15,
            bg="#1f2937",
            fg="white",
        )
        form.pack(padx=20, pady=10, fill="x")

        tk.Label(form, text="Nome:", bg="#1f2937", fg="white").grid(
            row=0, column=0, sticky="w"
        )
        self.entry_nome = tk.Entry(form, font=("Segoe UI", 12), width=30)
        self.entry_nome.grid(row=0, column=1, pady=5)

        tk.Label(form, text="Preço:", bg="#1f2937", fg="white").grid(
            row=1, column=0, sticky="w"
        )
        self.entry_preco = tk.Entry(form, font=("Segoe UI", 12), width=20)
        self.entry_preco.grid(row=1, column=1, pady=5)
        self.entry_preco.bind("<FocusOut>", self.formatar_moeda)

        tk.Label(form, text="Estoque:", bg="#1f2937", fg="white").grid(
            row=2, column=0, sticky="w"
        )
        self.entry_estoque = tk.Entry(form, font=("Segoe UI", 12), width=20)
        self.entry_estoque.grid(row=2, column=1, pady=5)

        tk.Label(form, text="Código:", bg="#1f2937", fg="white").grid(
            row=3, column=0, sticky="w"
        )
        self.entry_codigo = tk.Entry(form, font=("Segoe UI", 12), width=20)
        self.entry_codigo.grid(row=3, column=1, pady=5)

        tk.Button(
            form, text="Gerar", command=self.gerar_codigo, bg="#2563eb", fg="white"
        ).grid(row=3, column=2, padx=5)

        tk.Label(form, text="Validade:", bg="#1f2937", fg="white").grid(
            row=4, column=0, sticky="w"
        )

        self.entry_validade = DateEntry(
            form, date_pattern="dd/mm/yyyy", font=("Segoe UI", 12)
        )
        self.entry_validade.grid(row=4, column=1, pady=5)
        self.entry_validade.set_date(datetime.today())

        # BOTÕES
        self.botao_cadastrar = tk.Button(
            form,
            text="Cadastrar",
            command=self.cadastrar,
            bg="#16a34a",
            fg="white",
            width=12,
        )
        self.botao_cadastrar.grid(row=5, column=0, pady=10)

        self.botao_atualizar = tk.Button(
            form,
            text="Atualizar",
            command=self.atualizar,
            bg="#2563eb",
            fg="white",
            width=12,
        )
        self.botao_atualizar.grid(row=5, column=1)

        self.botao_excluir = tk.Button(
            form,
            text="Excluir",
            command=self.excluir,
            bg="#dc2626",
            fg="white",
            width=12,
        )
        self.botao_excluir.grid(row=5, column=2)

        if self.nivel != "admin":
            self.botao_cadastrar.config(state="disabled")
            self.botao_atualizar.config(state="disabled")
            self.botao_excluir.config(state="disabled")

    # ================= TABELA =================
    def criar_tabela(self):

        colunas = ("ID", "Nome", "Preço", "Estoque", "Código", "Validade")

        self.tree = ttk.Treeview(
            self.frame, columns=colunas, show="headings", height=10
        )

        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=120)

        self.tree.pack(padx=20, pady=10, fill="both", expand=True)

        self.tree.tag_configure("vencido", background="#7f1d1d", foreground="white")
        self.tree.tag_configure("baixo", background="#78350f", foreground="white")

        self.tree.bind("<<TreeviewSelect>>", self.carregar_dados)

    # ================= FUNÇÕES =================
    def gerar_codigo(self):
        codigo = "789" + str(random.randint(100000000, 999999999))
        self.entry_codigo.delete(0, tk.END)
        self.entry_codigo.insert(0, codigo[:13])

    def formatar_moeda(self, event=None):
        valor = self.entry_preco.get().replace(",", ".")
        try:
            valor = float(valor)
            self.entry_preco.delete(0, tk.END)
            self.entry_preco.insert(0, f"{valor:.2f}")
        except:
            self.entry_preco.delete(0, tk.END)

    # ================= CADASTRAR =================
    def cadastrar(self):

        nome = self.entry_nome.get()
        preco = self.entry_preco.get()
        estoque = self.entry_estoque.get()
        codigo = self.entry_codigo.get()
        validade = self.entry_validade.get()

        # 🔒 REGRA DE NEGÓCIO
        valido, erro = validar_produto_completo(nome, preco, estoque, codigo)

        if not valido:
            messagebox.showerror("Erro", erro)
            return

        if not validade:
            messagebox.showwarning("Atenção", "Informe a validade")
            return

        criar_produto(nome, float(preco), int(estoque), codigo, validade)

        messagebox.showinfo("Sucesso", "Produto cadastrado")
        self.listar()

    # ================= ATUALIZAR =================
    def atualizar(self):

        selecionado = self.tree.selection()
        if not selecionado:
            return

        id_produto = self.tree.item(selecionado)["values"][0]

        atualizar_produto(
            id_produto,
            self.entry_nome.get(),
            float(self.entry_preco.get()),
            int(self.entry_estoque.get()),
            self.entry_codigo.get(),
            self.entry_validade.get(),
        )

        messagebox.showinfo("Sucesso", "Produto atualizado")
        self.listar()

    # ================= EXCLUIR =================
    def excluir(self):

        selecionado = self.tree.selection()
        if not selecionado:
            return

        id_produto = self.tree.item(selecionado)["values"][0]

        deletar_produto(id_produto)
        messagebox.showinfo("Sucesso", "Produto excluído")
        self.listar()

    # ================= LISTAR =================
    def listar(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        produtos = listar_produtos()

        for produto in produtos:

            tag = ""

            # Produto vencido
            try:
                validade_data = datetime.strptime(produto[5], "%d/%m/%Y")
                if validade_data < datetime.today():
                    tag = "vencido"
            except:
                pass

            # Estoque baixo
            if produto[3] <= 5:
                tag = "baixo"

            self.tree.insert("", tk.END, values=produto, tags=(tag,))

    # ================= CARREGAR DADOS =================
    def carregar_dados(self, event):

        selecionado = self.tree.selection()
        if not selecionado:
            return

        valores = self.tree.item(selecionado)["values"]

        self.entry_nome.delete(0, tk.END)
        self.entry_nome.insert(0, valores[1])

        self.entry_preco.delete(0, tk.END)
        self.entry_preco.insert(0, valores[2])

        self.entry_estoque.delete(0, tk.END)
        self.entry_estoque.insert(0, valores[3])

        self.entry_codigo.delete(0, tk.END)
        self.entry_codigo.insert(0, valores[4])

        try:
            self.entry_validade.set_date(valores[5])
        except:
            pass
