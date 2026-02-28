import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from services.produto_service import buscar_por_codigo, baixar_estoque
from services.venda_service import criar_venda, adicionar_item_venda
from relatorio import gerar_relatorio_diario
from domain.venda_rules import validar_produto_para_venda, validar_venda_itens


class CaixaPDV:

    def __init__(self, master):

        self.janela = tk.Toplevel(master)
        self.janela.title("MercadoControl - PDV")
        self.janela.state("zoomed")

        self.total = 0

        self.criar_interface()

    # ================= FECHAR PDV =================
    def fechar_pdv(self):
        if messagebox.askyesno("Confirmar", "Deseja fechar o PDV?"):
            self.janela.destroy()

    # ================= INTERFACE =================
    def criar_interface(self):

        topo = tk.Frame(self.janela, bg="#1f2937", height=60)
        topo.pack(fill="x")

        tk.Label(
            topo,
            text="MERCADOCONTROL - PDV",
            bg="#1f2937",
            fg="white",
            font=("Segoe UI", 16, "bold"),
        ).pack(pady=15)

        principal = tk.Frame(self.janela)
        principal.pack(fill="both", expand=True, padx=20, pady=10)

        # ===== BLOCO CÓDIGO =====
        frame_codigo = tk.LabelFrame(
            principal,
            text="Leitura de Produto",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=10,
        )
        frame_codigo.pack(fill="x", pady=5)

        tk.Label(frame_codigo, text="Código").grid(row=0, column=0, padx=5)

        self.entry_codigo = tk.Entry(frame_codigo, font=("Segoe UI", 18), width=18)
        self.entry_codigo.grid(row=0, column=1, padx=5)
        self.entry_codigo.focus()

        tk.Label(frame_codigo, text="Qtd").grid(row=0, column=2, padx=5)

        self.entry_qtd = tk.Entry(frame_codigo, font=("Segoe UI", 18), width=5)
        self.entry_qtd.grid(row=0, column=3, padx=5)
        self.entry_qtd.insert(0, "1")

        self.entry_codigo.bind("<Return>", self.adicionar_produto)

        # ===== TABELA =====
        colunas = ("Produto", "Qtd", "Preço", "Subtotal")

        self.tree = ttk.Treeview(principal, columns=colunas, show="headings", height=12)

        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")

        self.tree.pack(fill="both", expand=True, pady=10)

        # ===== TOTAL =====
        frame_total = tk.Frame(principal)
        frame_total.pack(fill="x", pady=10)

        tk.Label(frame_total, text="TOTAL:", font=("Segoe UI", 18, "bold")).pack(
            side="left"
        )

        self.label_total = tk.Label(
            frame_total, text="R$ 0.00", font=("Segoe UI", 28, "bold"), fg="#16a34a"
        )
        self.label_total.pack(side="right")

        # ===== BOTÕES =====
        frame_botoes = tk.Frame(principal)
        frame_botoes.pack(pady=10)

        tk.Button(
            frame_botoes,
            text="Finalizar Venda (F2)",
            bg="#16a34a",
            fg="white",
            width=18,
            command=self.finalizar_venda,
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            frame_botoes,
            text="Remover Item",
            bg="#dc2626",
            fg="white",
            width=15,
            command=self.remover_item,
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            frame_botoes,
            text="Relatório Diário",
            bg="#2563eb",
            fg="white",
            width=18,
            command=gerar_relatorio_diario,
        ).grid(row=0, column=2, padx=10)

        tk.Button(
            frame_botoes,
            text="❌ Fechar PDV",
            bg="#6b7280",
            fg="white",
            width=18,
            command=self.fechar_pdv,
        ).grid(row=0, column=3, padx=10)

        self.janela.bind("<F2>", lambda e: self.finalizar_venda())

    # ================= ADICIONAR PRODUTO =================
    def adicionar_produto(self, event=None):

        codigo = self.entry_codigo.get().strip()

        try:
            quantidade = int(self.entry_qtd.get())
        except:
            quantidade = 1

        if quantidade <= 0:
            quantidade = 1

        produto = buscar_por_codigo(codigo)

        valido, erro = validar_produto_para_venda(produto, quantidade)

        if not valido:
            messagebox.showerror("Erro", erro)
            return

        produto_id, nome, preco, estoque, validade = produto

        # 🔒 BLOQUEAR PRODUTO VENCIDO
        try:
            validade_data = datetime.strptime(validade, "%d/%m/%Y")
            if validade_data < datetime.today():
                messagebox.showerror("Produto Vencido", "Este produto está vencido.")
                return
        except:
            pass

        if estoque < quantidade:
            messagebox.showwarning("Aviso", "Estoque insuficiente")
            return

        subtotal = preco * quantidade

        self.tree.insert("", tk.END, values=(nome, quantidade, preco, subtotal))

        self.total += subtotal
        self.label_total.config(text=f"R$ {self.total:.2f}")

        self.entry_codigo.delete(0, tk.END)
        self.entry_qtd.delete(0, tk.END)
        self.entry_qtd.insert(0, "1")

    # ================= REMOVER ITEM =================
    def remover_item(self):

        selecionado = self.tree.selection()

        if not selecionado:
            return

        valores = self.tree.item(selecionado)["values"]
        subtotal = float(valores[3])

        self.total -= subtotal
        self.label_total.config(text=f"R$ {self.total:.2f}")

        self.tree.delete(selecionado)

    # ================= FINALIZAR VENDA =================
    def finalizar_venda(self):

        if self.total == 0:
            return

        venda_id = criar_venda(self.total)
        itens = self.tree.get_children()

        valido, erro = validar_venda_itens(itens)

        if not valido:
         messagebox.showwarning("Atenção", erro)
        return
        for item in self.tree.get_children():

            nome, qtd, preco, _ = self.tree.item(item)["values"]

            # Buscar novamente produto para pegar ID correto
            produto = buscar_por_codigo(
                next(
                    (self.tree.item(i)["values"][0] for i in self.tree.get_children()),
                    None,
                )
            )

            # Forma segura: buscar pelo nome
            produto = None
            from services.produto_service import listar_produtos

            for p in listar_produtos():
                if p[1] == nome:
                    produto = p
                    break

            if not produto:
                continue

            produto_id = produto[0]

            adicionar_item_venda(venda_id, produto_id, qtd, preco)
            baixar_estoque(produto_id, qtd)

        messagebox.showinfo("Venda", "Venda finalizada com sucesso!")

        self.tree.delete(*self.tree.get_children())
        self.total = 0
        self.label_total.config(text="R$ 0.00")
