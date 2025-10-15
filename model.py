import sqlite3

def cadastrar_livro(nome, autor):

    with sqlite3.connect('livros.db') as con:
        con.execute('''
        INSERT INTO livros (nome, autor) 
        VALUES (?, ?);
        ''', (nome, autor))
        con.commit()

def listagem_de_livros():

    with sqlite3.connect('livros.db') as con:
        cursor = con.execute('''
        SELECT nome, autor
        FROM livros;
        ''')
        livros = cursor.fetchall()
        return livros

def deletar_livro(nome):
    with sqlite3.connect('livros.db') as con:
        con.execute('''
        DELETE FROM livros
        WHERE nome = ?;
        ''', [nome])
        con.commit()

def atualizar_livro(nome, novo_nome, novo_autor):
    with sqlite3.connect('livros.db') as con:
        con.execute('''
        UPDATE livros
        SET nome = ?, autor = ?
        WHERE nome = ?;
        ''', (novo_nome, novo_autor, nome))
        con.commit()

def setup():

    with sqlite3.connect('livros.db') as con:
        con.execute('''
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            autor TEXT
        );
        ''')
        con.commit()