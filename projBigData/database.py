import sqlite3
import os

class Database:
    def __init__(self, db_name="sistema_vendas.db"):
        self.db_name = db_name
        self.init_db()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabela clientes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                cpf TEXT PRIMARY KEY,
                nome_cli TEXT NOT NULL,
                telefone TEXT,
                email TEXT,
                endereco TEXT
            )
        ''')
        
        # Tabela produtos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id_prod INTEGER PRIMARY KEY AUTOINCREMENT,
                categoria TEXT NOT NULL,
                marca TEXT NOT NULL,
                nome_prod TEXT NOT NULL,
                preco REAL NOT NULL,
                estoque INTEGER NOT NULL
            )
        ''')
        
        # Tabela vendas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS vendas (
                id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
                cpf TEXT,
                data_venda DATE DEFAULT (date('now')),
                valor_total REAL NOT NULL,
                FOREIGN KEY (cpf) REFERENCES clientes (cpf)
            )
        ''')
        
        # Tabela vendas_detalhe
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS vendas_detalhe (
                id_detalhe INTEGER PRIMARY KEY AUTOINCREMENT,
                id_venda INTEGER,
                id_prod INTEGER,
                quantidade INTEGER NOT NULL,
                preco_unt REAL NOT NULL,
                subtotal REAL NOT NULL,
                FOREIGN KEY (id_venda) REFERENCES vendas (id_venda),
                FOREIGN KEY (id_prod) REFERENCES produtos (id_prod)
            )
        ''')
        
        # Inserir alguns dados de exemplo
        self.insert_sample_data(cursor)
        
        conn.commit()
        conn.close()
    
    def insert_sample_data(self, cursor):
        # Verificar se já existem dados
        cursor.execute("SELECT COUNT(*) FROM clientes")
        if cursor.fetchone()[0] == 0:
            # Inserir clientes de exemplo
            clientes = [
                ('123.456.789-00', 'João Silva', '(11) 9999-8888', 'joao@email.com', 'Rua A, 123'),
                ('987.654.321-00', 'Maria Santos', '(11) 7777-6666', 'maria@email.com', 'Rua B, 456')
            ]
            cursor.executemany('''
                INSERT INTO clientes (cpf, nome_cli, telefone, email, endereco)
                VALUES (?, ?, ?, ?, ?)
            ''', clientes)
            
            # Inserir produtos de exemplo
            produtos = [
                ('Eletrônicos', 'Samsung', 'Smartphone Galaxy', 1500.00, 10),
                ('Eletrônicos', 'LG', 'TV 55" 4K', 2500.00, 5),
                ('Informática', 'Dell', 'Notebook Inspiron', 3000.00, 8),
                ('Casa', 'Britânia', 'Ventilador Turbo', 200.00, 15)
            ]
            cursor.executemany('''
                INSERT INTO produtos (categoria, marca, nome_prod, preco, estoque)
                VALUES (?, ?, ?, ?, ?)
            ''', produtos)

# Funções auxiliares para operações comuns
def execute_query(query, params=()):
    conn = sqlite3.connect("sistema_vendas.db")
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    conn.close()

def fetch_all(query, params=()):
    conn = sqlite3.connect("sistema_vendas.db")
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def fetch_one(query, params=()):
    conn = sqlite3.connect("sistema_vendas.db")
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchone()
    conn.close()
    return result