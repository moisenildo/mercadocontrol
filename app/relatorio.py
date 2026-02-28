from banco import cursor
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import datetime
import os


def gerar_relatorio_diario():

    hoje = datetime.datetime.now().strftime("%d/%m/%Y")

    cursor.execute(
        """
        SELECT SUM(total) FROM vendas
        WHERE data LIKE ?
        """,
        (f"{hoje}%",),
    )

    total = cursor.fetchone()[0]

    if not total:
        total = 0

    nome_arquivo = f"relatorio_{hoje.replace('/', '-')}.pdf"

    c = canvas.Canvas(nome_arquivo, pagesize=A4)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 800, "MERCADOCONTROL")
    c.drawString(180, 770, "Relatório Diário")

    c.setFont("Helvetica", 12)
    c.drawString(100, 720, f"Data: {hoje}")
    c.drawString(100, 690, f"Total vendido: R$ {total:.2f}")

    c.save()

    os.startfile(nome_arquivo)
