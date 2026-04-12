import sqlite3
import pandas as pd
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
def init_tabelas():
    tabela_init_lista_produtos = """CREATE TABLE IF NOT EXISTS lista_produtos (
                    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL UNIQUE,
                    preco FLOAT NOT NULL,
                    setor TEXT NOT NULL
                    )"""
    cursor.execute(tabela_init_lista_produtos)
    conexao.commit()

    tabela_init_carrinho = """CREATE TABLE IF NOT EXISTS tabela_carrinho (
                    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                    nome_produto TEXT NOT NULL UNIQUE,
                    preco FLOAT NOT NULL,
                    quantidade INTEGER NOT NULL        
                    )"""
    cursor.execute(tabela_init_carrinho)
    conexao.commit()

    tabela_valor_total = """CREATE TABLE IF NOT EXISTS valor_total (
                    id INTEGER PRIMARY KEY,
                    valor FLOAT NOT NULL PRIMARY KEY)"""
    cursor.execute(tabela_valor_total)
    conexao.commit()

# COMANDOS LISTA DE PRODUTOS
def insert_produto_lista_produtos(produto_tupla):
    insert = """INSERT INTO lista_produtos
                (nome, preco, setor) VALUES 
                (?,?,?)"""
    cursor.execute(insert,produto_tupla)
    conexao.commit()

def delete_produto_lista_produtos(id):
    delete = "DELETE FROM lista_produtos WHERE id = ?"
    cursor.execute(delete,id)
    conexao.commit()

def listar_produtos():
    select = "SELECT * FROM lista_produtos"
    df = pd.read_sql_query(select, conexao)
    print(df.to_string(index=False))

def listar_produtos_ordem_alfabetica():
    order_by = "SELECT * FROM lista_produtos ORDER BY nome ASC"
    df = pd.read_sql_query(order_by, conexao)
    print(df.to_string(index=False))

def listar_produtos_filtro_preco(minimo,maximo,ordem):
    if ordem.upper() not in ["ASC", "DESC"]:
        raise ValueError("A ordem deve ser 'ASC' ou 'DESC'")
    order_by = f"SELECT * FROM lista_produtos WHERE preco BETWEEN ? AND ? ORDER BY preco " + ordem.upper()
    df = pd.read_sql_query(order_by, conexao, params=[minimo,maximo])
    print(df.to_string(index=False))

def listar_produtos_filtro_setor(setor):
    select = "SELECT * FROM lista_produtos WHERE setor == ?"
    df = pd.read_sql_query(select,conexao,params=[setor])
    print(df.to_string(index=False))

def select_produto(id):
    select = "SELECT nome, preco FROM lista_produtos WHERE id == ?"
    df = pd.read_sql_query(select, conexao,params=[id])
    if not df.empty:
        return tuple(df.values[0])
    else:
        return (None, None)

# COMANDOS CARRINHO
def insert_produto_carrinho(produto_dados):
    insert = """INSERT INTO tabela_carrinho
                (nome_produto, preco, quantidade) VALUES 
                (?,?,?)"""
    cursor.execute(insert,produto_dados)
    conexao.commit()

def update_produto_carrinho_quantidade(quantidade, nome):
    update = "UPDATE tabela_carrinho SET quantidade = quantidade + ? WHERE nome_produto = ?"
    cursor.execute(update,(quantidade, nome))
    conexao.commit()

def delete_produto_carrinho(id):
    delete = "DELETE FROM tabela_carrinho WHERE id = ?"
    cursor.execute(delete,id)
    conexao.commit()
def select_produto_carrinho(id):
    select = "SELECT preco, quantidade FROM tabela_carrinho WHERE id == ?"
    df = pd.read_sql_query(select, conexao,params=[id])
    return tuple(df.values[0])
def listar_produtos_carrinho():
    select = "SELECT * FROM tabela_carrinho"
    df = pd.read_sql_query(select, conexao)
    if not df.empty:
        print(df.to_string(index=False))
    else:
        print("Carrinho vazio...")

def existe_produto_carrinho(nome):
    select = "SELECT EXISTS(SELECT 1 FROM tabela_carrinho WHERE nome_produto == ?)"
    df = pd.read_sql_query(select, conexao,params=[nome])
    return bool(df.iloc[0,0])

def limpar_carrinho():
    delete = "DELETE FROM tabela_carrinho"
    reset_seq = "UPDATE sqlite_sequence SET seq = 0 WHERE name = 'tabela_carrinho'"
    cursor.execute(delete)
    cursor.execute(reset_seq)
    conexao.commit()

def fechar_conexao():
    conexao.close()

def increment_valor_total(valor):
    update = "UPDATE valor_total SET valor = valor + ?"
    cursor.execute(update,(valor,))
    conexao.commit()

def decrement_valor_total(valor):
    update = "UPDATE valor_total SET valor = valor - ?"
    cursor.execute(update,(valor,))
    conexao.commit()

def reset_valor_total():
    update = "UPDATE valor_total SET valor = 0"
    cursor.execute(update)
    conexao.commit()

def select_valor_total():
    select = "SELECT valor FROM valor_total"
    df = pd.read_sql_query(select,conexao)
    if not df.empty:
        return df.iloc[0,0]
    else:
        return 0.0