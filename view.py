import controller, tkinter as tk

tela_principal = tk.Tk()


def menu_livros():
    frame_livros = tk.Toplevel(tela_principal, width=500, height=400)

def menu_usuarios():
    frame_usuarios = tk.Toplevel(tela_principal, width=500, height=400)

def inicializacao():
    tela_principal.title("Livraria Eletrônica")
    tela_principal.geometry("500x400+100+100")

    botao_menu_livros = tk.Button(tela_principal, text="Administrador de livros", command=menu_livros)
    botao_menu_livros.pack()

    botao_menu_usuarios = tk.Button(tela_principal, text="Administrador de usuários", command=menu_usuarios)
    botao_menu_usuarios.pack()

    tela_principal.mainloop()
    
    
