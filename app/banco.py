import datetime
import os
import psycopg2
from app.utils.security import criptografar_senha

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise Exception("DATABASE_URL não configurada")

conn = psycopg2.connect(DATABASE_URL, sslmode="require")
cursor = conn.cursor()


def criar_tabelas():

    # ==========================
    # EMPRESAS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS empresas (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(150) NOT NULL,
            cnpj VARCHAR(30),
            plano VARCHAR(50) DEFAULT 'basico',
            data_criacao VARCHAR(20),
            ativo BOOLEAN DEFAULT TRUE
        )
    """
    )

    # ==========================
    # MODULOS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS modulos (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(100) UNIQUE NOT NULL
        )
    """
    )

    # ==========================
    # EMPRESA_MODULOS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS empresa_modulos (
            id SERIAL PRIMARY KEY,
            empresa_id INTEGER REFERENCES empresas(id),
            modulo_id INTEGER REFERENCES modulos(id)
        )
    """
    )

    # ==========================
    # PLANOS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS planos (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(50) UNIQUE,
            limite_produtos INTEGER,
            limite_usuarios INTEGER
        )
    """
    )

    # ==========================
    # USUARIOS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id SERIAL PRIMARY KEY,
            usuario VARCHAR(100) UNIQUE,
            senha VARCHAR(200),
            nivel VARCHAR(50),
            empresa_id INTEGER REFERENCES empresas(id)
        )
    """
    )

    # ==========================
    # PRODUTOS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS produtos (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(200),
            preco NUMERIC(10,2),
            estoque INTEGER,
            empresa_id INTEGER REFERENCES empresas(id)
        )
    """
    )

    # ==========================
    # VENDAS
    # ==========================
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS vendas (
            id SERIAL PRIMARY KEY,
            data VARCHAR(20),
            total NUMERIC(10,2),
            empresa_id INTEGER REFERENCES empresas(id)
        )
    """
    )

    conn.commit()

    seed_inicial()


def seed_inicial():

    # PLANOS
    planos = [("basico", 200, 2), ("pro", 2000, 5), ("premium", -1, -1)]

    for plano in planos:
        cursor.execute(
            """
            INSERT INTO planos (nome, limite_produtos, limite_usuarios)
            VALUES (%s, %s, %s)
            ON CONFLICT (nome) DO NOTHING
        """,
            plano,
        )

    # MODULOS
    modulos_padrao = ["mercado", "grafica"]

    for modulo in modulos_padrao:
        cursor.execute(
            """
            INSERT INTO modulos (nome)
            VALUES (%s)
            ON CONFLICT (nome) DO NOTHING
        """,
            (modulo,),
        )

    # EMPRESA PADRAO
    cursor.execute("SELECT id FROM empresas WHERE id=1")
    empresa = cursor.fetchone()

    if not empresa:
        cursor.execute(
            """
            INSERT INTO empresas (nome, plano, data_criacao)
            VALUES (%s, %s, %s)
        """,
            ("Empresa Demo", "premium", datetime.datetime.now().strftime("%d/%m/%Y")),
        )

    # VINCULAR MODULOS
    cursor.execute("SELECT id FROM modulos")
    todos_modulos = cursor.fetchall()

    for modulo in todos_modulos:
        cursor.execute(
            """
            INSERT INTO empresa_modulos (empresa_id, modulo_id)
            VALUES (%s, %s)
            ON CONFLICT DO NOTHING
        """,
            (1, modulo[0]),
        )

    # ADMIN PADRAO


    # Sempre recria admin corretamente
    cursor.execute("DELETE FROM usuarios WHERE usuario=%s", ("admin",))

    senha_admin = criptografar_senha("123")

    cursor.execute(
        """
        INSERT INTO usuarios (usuario, senha, nivel, empresa_id)
        VALUES (%s, %s, %s, %s)
    """,
        ("admin", senha_admin, "admin", 1),
)

conn.commit()
