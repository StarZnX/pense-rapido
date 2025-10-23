import mysql.connector
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database='sistemadeBete',
)
cursor = conexao.cursor()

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

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

def open_login():
    def login_tela():
        email = entry_email.get()
        senha = entry_senha.get()
        if email and senha:
            if login(email, senha):
                messagebox.showinfo("Sucesso", "Login realizado com sucesso!")
                logado = ctk.CTkToplevel().title("Logado")
                logado
                tk.Label()
                
            else:
                messagebox.showerror("Erro", "Email ou senha incorretos!")
            entry_email.delete(0, ctk.END)
            entry_senha.delete(0, ctk.END)
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    janel = ctk.CTkToplevel()
    janel.title("Login")
    janel.geometry("300x250")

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

janela = ctk.CTk()
janela.geometry("400x350")
janela.title("Banco de Dados")
janela.resizable(False, False)
janela.protocol("WM_DELETE_WINDOW", lambda: None)

ctk.CTkLabel(janela, text="Tela de Cadastro", font=("Georgia", 20)).pack(pady=20)

ctk.CTkButton(janela, text="Login", command=open_login, width=200, corner_radius=20).pack(pady=10)
ctk.CTkButton(janela, text="Cadastro", command=open_cadastrar, width=200, corner_radius=20).pack(pady=10)
ctk.CTkButton(janela, text="Fechar", command=janela.quit, width=100, corner_radius=20).place(x=270, y=300)

janela.mainloop()
conexao.close()
