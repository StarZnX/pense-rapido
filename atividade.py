import mysql.connector
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

bd = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='biblioteca',
)
cursor = bd.cursor()

button_style = {
    "font": ("Arial", 12, "bold"),
    "bg": "#234BAE",
    "fg": "white",
    "relief": "raised",
    "width": 20,
    "height": 2,
    "bd": 4
}

def cadastrar_user():
    janela_cadastro = tk.Toplevel()
    janela_cadastro.title("Cadastro de Usuário")
    janela_cadastro.geometry("300x300")

    tk.Label(janela_cadastro, text="Nome:").pack(pady=5)
    entry_nome = tk.Entry(janela_cadastro)
    entry_nome.pack()

    tk.Label(janela_cadastro, text="Email:").pack(pady=5)
    entry_email = tk.Entry(janela_cadastro)
    entry_email.pack()

    tk.Label(janela_cadastro, text="CPF:").pack(pady=5)
    entry_cpf = tk.Entry(janela_cadastro)
    entry_cpf.pack()

    def salvar_usuario():
        nome = entry_nome.get()
        email = entry_email.get()
        cpf = entry_cpf.get()

        if nome and email and cpf:
            cursor.execute("INSERT INTO usuario (nome, email, cpf) VALUES (%s, %s, %s)", (nome, email, cpf))
            bd.commit()
            messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
            janela_cadastro.destroy()
        else:
            messagebox.showerror("Erro", "Preencha todos os campos.")

    tk.Button(janela_cadastro, text="Salvar", command=salvar_usuario, **button_style).pack(pady=20)

def cadastrar_livro():
    janela_livro = tk.Toplevel()
    janela_livro.title("Cadastro de Livro")
    janela_livro.geometry("300x300")

    tk.Label(janela_livro, text="Título:").pack(pady=5)
    entry_titulo = tk.Entry(janela_livro)
    entry_titulo.pack()

    tk.Label(janela_livro, text="Autor:").pack(pady=5)
    entry_autor = tk.Entry(janela_livro)
    entry_autor.pack()

    tk.Label(janela_livro, text="Quantidade:").pack(pady=5)
    entry_qtd = tk.Entry(janela_livro)
    entry_qtd.pack()

    def salvar_livro():
        titulo = entry_titulo.get()
        autor = entry_autor.get()
        try:
            qtd = int(entry_qtd.get())
        except:
            qtd = 0

        if titulo and qtd > 0:
            cursor.execute("INSERT INTO livros (nome, autor, disponivel) VALUES (%s, %s, %s)",
                           (titulo, autor, qtd))
            bd.commit()
            messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")
            janela_livro.destroy()
        else:
            messagebox.showerror("Erro", "Preencha os campos corretamente.")

    tk.Button(janela_livro, text="Salvar", command=salvar_livro, **button_style).pack(pady=20)

def disponiveis():
    janela_disp = tk.Toplevel()
    janela_disp.title("Livros Disponíveis")
    janela_disp.geometry("400x400")
    janela_disp.config(bg="#f0f0f0")

    tk.Label(janela_disp, text="Livros Disponíveis", font=("Arial", 14)).pack(pady=10)

    cursor.execute("SELECT id, nome, autor FROM livros WHERE disponivel = true")
    livros = cursor.fetchall()

    for livro in livros:
        info = f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]}"
        tk.Label(janela_disp, text=info, bg="#f0f0f0").pack(anchor="w", padx=10)


def emprestar_livro():
    janela_emp = tk.Toplevel()
    janela_emp.title("Emprestar Livro")
    janela_emp.geometry("300x300")

    tk.Label(janela_emp, text="ID do Livro:").pack(pady=5)
    entry_id_livro = tk.Entry(janela_emp)
    entry_id_livro.pack()

    tk.Label(janela_emp, text="ID do Usuário:").pack(pady=5)
    entry_id_usuario = tk.Entry(janela_emp)
    entry_id_usuario.pack()

    def confirmar_emprestimo():
        try:
            id_livro = int(entry_id_livro.get())
            id_usuario = int(entry_id_usuario.get())
        except:
            messagebox.showerror("Erro", "IDs inválidos.")
            return

        hoje = datetime.today().date()
        devolucao = hoje + timedelta(days=7)

        cursor.execute("SELECT disponiveis FROM livros WHERE id = %s", (id_livro,))
        resultado = cursor.fetchone()

        if resultado and resultado[0] > 0:
            cursor.execute("""
                INSERT INTO emprestimos (id_livro, id_usuario, data_emprestimo, data_devolucao)
                VALUES (%s, %s, %s, %s)
            """, (id_livro, id_usuario, hoje, devolucao))

            cursor.execute("UPDATE livros SET disponiveis = disponiveis - 1 WHERE id = %s", (id_livro,))
            bd.commit()
            messagebox.showinfo("Sucesso", "Livro emprestado com sucesso!")
            janela_emp.destroy()
        else:
            messagebox.showerror("Erro", "Livro indisponível.")

    tk.Button(janela_emp, text="Confirmar Empréstimo", command=confirmar_emprestimo, **button_style).pack(pady=20)

def devolver():
    janela_devolver = tk.Toplevel()
    janela_devolver.title("Devolver Livro")
    janela_devolver.geometry("300x300")

    tk.Label(janela_devolver, text="ID do Livro:").pack(pady=5)
    entry_id_livro = tk.Entry(janela_devolver)
    entry_id_livro.pack()

    tk.Label(janela_devolver, text="ID do Usuário:").pack(pady=5)
    entry_id_usuario = tk.Entry(janela_devolver)
    entry_id_usuario.pack()

    def confirmar_devolucao():
        try:
            id_livro = int(entry_id_livro.get())
            id_usuario = int(entry_id_usuario.get())
        except:
            messagebox.showerror("Erro", "IDs inválidos.")
            return

        cursor.execute("""
            SELECT id FROM emprestimos WHERE id_livro = %s AND id_usuario = %s
        """, (id_livro, id_usuario))
        resultado = cursor.fetchone()

        if resultado:
            cursor.execute("DELETE FROM emprestimos WHERE id = %s", (resultado[0],))
            cursor.execute("UPDATE livros SET disponiveis = disponiveis + 1 WHERE id = %s", (id_livro,))
            bd.commit()
            messagebox.showinfo("Sucesso", "Livro devolvido com sucesso!")
            janela_devolver.destroy()
        else:
            messagebox.showerror("Erro", "Empréstimo não encontrado.")

    tk.Button(janela_devolver, text="Confirmar Devolução", command=confirmar_devolucao, **button_style).pack(pady=20)

janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("500x550")
janela.config(bg="#f0f0f0")
janela.resizable(False, False)

tk.Label(janela, text="Bem-Vindo à Biblioteca", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=20)

tk.Button(janela, text="Cadastrar Usuário", command=cadastrar_user, **button_style).pack(pady=10)
tk.Button(janela, text="Cadastrar Livro", command=cadastrar_livro, **button_style).pack(pady=10)
tk.Button(janela, text="Ver Disponíveis", command=disponiveis, **button_style).pack(pady=10)
tk.Button(janela, text="Emprestar Livro", command=emprestar_livro, **button_style).pack(pady=10)
tk.Button(janela, text="Devolver Livro", command=devolver, **button_style).pack(pady=10)
tk.Button(janela, text="Sair", command=janela.destroy, width=10, height=2).pack(pady=30)

janela.mainloop()
