import model

def cadastrar_livro(nome, autor):

    model.cadastrar_livro(nome, autor)

def Listagem_de_livros():
    listagem = model.listagem_de_livros()
    if not listagem:
        return False
    else:
        return listagem

def deletar_livro(nome):
    model.deletar_livro(nome)

def atualizar_livro(nome, novo_nome, novo_autor):
    model.atualizar_livro(nome, novo_nome, novo_autor)