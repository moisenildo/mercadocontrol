import shutil
import os
from datetime import datetime


def fazer_backup():

    if not os.path.exists("backup"):
        os.makedirs("backup")

    data = datetime.now().strftime("%d-%m-%Y_%H-%M")

    origem = "mercado.db"
    destino = f"backup/mercado_backup_{data}.db"

    shutil.copy(origem, destino)
