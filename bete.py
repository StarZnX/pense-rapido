import mysql.connector
import customtkinter as ctk
from tkinter import messagebox

# Conexão com o banco de dados MySQL
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="sistemadeBiblioteca",
)
cursor = conexao.cursor()

# Funções do banco de dados
def cadastrar_livro(titulo, autor, genero, ano_publicacao, quantidade):
    banco = '''INSERT INTO livros (titulo, autor, genero, ano_publicacao, quantidade) 
               VALUES (%s, %s, %s, %s, %s)'''
    valores = (titulo, autor, genero, ano_publicacao, quantidade)
    cursor.execute(banco, valores)
    conexao.commit()

def realizar_emprestimo(id_usuario, id_livro):
    banco = '''INSERT INTO emprestimos (id_usuario, id_livro, data_emprestimo, data_devolucao) 
               VALUES (%s, %s, CURRENT_DATE, DATE_ADD(CURRENT_DATE, INTERVAL 7 DAY))'''
    valores = (id_usuario, id_livro)
    cursor.execute(banco, valores)
    conexao.commit()

def cadastro(nome, email, senha):
    banco = '''INSERT INTO usuario(nome, email, senha) VALUES (%s, %s, %s)'''
    valores = (nome, email, senha)
    cursor.execute(banco, valores)
    conexao.commit()

def login(email, senha):
    verifica = '''SELECT * FROM usuario WHERE email = %s AND senha = %s'''
    valores = (email, senha)
    cursor.execute(verifica, valores)
    return bool(cursor.fetchone())

# Interface Gráfica
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Função de login
def open_login():
    def login_tela():
        email = entry_email.get()
        senha = entry_senha.get()
        if email and senha:
            if login(email, senha):
                messagebox.showinfo("Sucesso", "Login realizado com sucesso!")
            else:
                messagebox.showerror("Erro", "Email ou senha incorretos!")
            entry_email.delete(0, ctk.END)
            entry_senha.delete(0, ctk.END)
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    janel = ctk.CTkToplevel()
    janel.title("Login")
    janel.geometry("300x250")
    
    # Posição da janela baseada na janela principal
    largura_janela = 300
    altura_janela = 250
    x = janela.winfo_x() + (janela.winfo_width() // 2) - (largura_janela // 2)
    y = janela.winfo_y() + (janela.winfo_height() // 2) - (altura_janela // 2)
    janel.geometry(f"{largura_janela}x{altura_janela}+{x}+{y}")

    ctk.CTkLabel(janel, text="Email:").pack(pady=5)
    entry_email = ctk.CTkEntry(janel)
    entry_email.pack(pady=5)

    ctk.CTkLabel(janel, text="Senha:").pack(pady=5)
    entry_senha = ctk.CTkEntry(janel, show="*")
    entry_senha.pack(pady=5)

    login_button = ctk.CTkButton(janel, text="Logar", command=login_tela, corner_radius=20)
    login_button.pack(pady=10)
    login_button.bind('<Return>', lambda event: login_tela())
    login_button.focus_set()

# Função de cadastro de usuário
def open_cadastrar():
    def cadastro_tela():
        nome = entry_nome.get()
        email = entry_email.get()
        senha = entry_senha.get()

        if nome and email and senha:
            cadastro(nome, email, senha)
            messagebox.showinfo("Sucesso", "Cadastro realizado com sucesso!")
            entry_nome.delete(0, ctk.END)
            entry_email.delete(0, ctk.END)
            entry_senha.delete(0, ctk.END)
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    janel = ctk.CTkToplevel()
    janel.title("Cadastro")
    janel.geometry("300x300")
    
    # Posição da janela baseada na janela principal
    largura_janela = 300
    altura_janela = 300
    x = janela.winfo_x() + (janela.winfo_width() // 2) - (largura_janela // 2)
    y = janela.winfo_y() + (janela.winfo_height() // 2) - (altura_janela // 2)
    janel.geometry(f"{largura_janela}x{altura_janela}+{x}+{y}")

    ctk.CTkLabel(janel, text="Nome:").pack(pady=5)
    entry_nome = ctk.CTkEntry(janel)
    entry_nome.pack(pady=5)

    ctk.CTkLabel(janel, text="Email:").pack(pady=5)
    entry_email = ctk.CTkEntry(janel)
    entry_email.pack(pady=5)

    ctk.CTkLabel(janel, text="Senha:").pack(pady=5)
    entry_senha = ctk.CTkEntry(janel, show="*")
    entry_senha.pack(pady=5)

    cadastro_button = ctk.CTkButton(janel, text="Cadastrar", command=cadastro_tela, corner_radius=20)
    cadastro_button.pack(pady=10)
    cadastro_button.bind('<Return>', lambda event: cadastro_tela())
    cadastro_button.focus_set()

# Função de cadastro de livro
def open_cadastrar_livro():
    def cadastrar_tela():
        titulo = entry_titulo.get()
        autor = entry_autor.get()
        genero = entry_genero.get()
        ano_publicacao = entry_ano_publicacao.get()
        quantidade = entry_quantidade.get()

        if titulo and autor and genero and ano_publicacao and quantidade:
            try:
                cadastrar_livro(titulo, autor, genero, ano_publicacao, quantidade)
                messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")
                entry_titulo.delete(0, ctk.END)
                entry_autor.delete(0, ctk.END)
                entry_genero.delete(0, ctk.END)
                entry_ano_publicacao.delete(0, ctk.END)
                entry_quantidade.delete(0, ctk.END)
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar: {e}")
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    janel = ctk.CTkToplevel()
    janel.title("Cadastro de Livro")
    janel.geometry("350x400")
    
    # Posição da janela baseada na janela principal
    largura_janela = 350
    altura_janela = 400
    x = janela.winfo_x() + (janela.winfo_width() // 2) - (largura_janela // 2)
    y = janela.winfo_y() + (janela.winfo_height() // 2) - (altura_janela // 2)
    janel.geometry(f"{largura_janela}x{altura_janela}+{x}+{y}")

    ctk.CTkLabel(janel, text="Título:").pack(pady=3)
    entry_titulo = ctk.CTkEntry(janel)
    entry_titulo.pack()

    ctk.CTkLabel(janel, text="Autor:").pack(pady=3)
    entry_autor = ctk.CTkEntry(janel)
    entry_autor.pack()

    ctk.CTkLabel(janel, text="Gênero:").pack(pady=3)
    entry_genero = ctk.CTkEntry(janel)
    entry_genero.pack()

    ctk.CTkLabel(janel, text="Ano de Publicação:").pack(pady=3)
    entry_ano_publicacao = ctk.CTkEntry(janel)
    entry_ano_publicacao.pack()

    ctk.CTkLabel(janel, text="Quantidade:").pack(pady=3)
    entry_quantidade = ctk.CTkEntry(janel)
    entry_quantidade.pack()

    botao = ctk.CTkButton(janel, text="Cadastrar Livro", command=cadastrar_tela)
    botao.pack(pady=20)

# Função de empréstimo de livro
def open_emprestar_livro():
    def emprestar_tela():
        id_usuario = entry_id_usuario.get()
        id_livro = entry_id_livro.get()

        if id_usuario and id_livro:
            try:
                realizar_emprestimo(id_usuario, id_livro)
                messagebox.showinfo("Sucesso", "Empréstimo realizado com sucesso!")
                entry_id_usuario.delete(0, ctk.END)
                entry_id_livro.delete(0, ctk.END)
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao realizar empréstimo: {e}")
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    janel = ctk.CTkToplevel()
    janel.title("Empréstimo de Livro")
    janel.geometry("300x250")
    
    # Posição da janela baseada na janela principal
    largura_janela = 300
    altura_janela = 250
    x = janela.winfo_x() + (janela.winfo_width() // 2) - (largura_janela // 2)
    y = janela.winfo_y() + (janela.winfo_height() // 2) - (altura_janela // 2)
    janel.geometry(f"{largura_janela}x{altura_janela}+{x}+{y}")

    ctk.CTkLabel(janel, text="ID do Usuário:").pack(pady=3)
    entry_id_usuario = ctk.CTkEntry(janel)
    entry_id_usuario.pack()

    ctk.CTkLabel(janel, text="ID do Livro:").pack(pady=3)
    entry_id_livro = ctk.CTkEntry(janel)
    entry_id_livro.pack()

    botao = ctk.CTkButton(janel, text="Emprestar Livro", command=emprestar_tela)
    botao.pack(pady=20)

# Janela principal
janela = ctk.CTk()
janela.geometry("400x350")
janela.title("Biblioteca")
janela.resizable(False, False)
janela.protocol("WM_DELETE_WINDOW", lambda: None)

ctk.CTkLabel(janela, text="Sistema de Biblioteca", font=("Georgia", 20)).pack(pady=20)

# Botões da janela principal
ctk.CTkButton(janela, text="Login", command=open_login, width=200, corner_radius=20).pack(pady=10)
ctk.CTkButton(janela, text="Cadastro", command=open_cadastrar, width=200, corner_radius=20).pack(pady=10)
ctk.CTkButton(janela, text="Cadastrar Livro", command=open_cadastrar_livro, width=200, corner_radius=20).pack(pady=10)
ctk.CTkButton(janela, text="Emprestar Livro", command=open_emprestar_livro, width=200, corner_radius=20).pack(pady=10)
ctk.CTkButton(janela, text="Fechar", command=janela.quit, width=100, corner_radius=20).place(x=270, y=300)

janela.mainloop()
conexao.close()
