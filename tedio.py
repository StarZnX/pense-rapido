import mysql.connector
import customtkinter as ctk
import random

# Conexão com MySQL
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="tediopontopy"
)
cursor = conexao.cursor()

modo = None
assunto_selecionado = None

def mostrar_tela(frame):
    for f in [tela_menu, tela_assuntos, tela_pergunta, tela_cadastro]:
        f.pack_forget()
    frame.pack(expand=True, fill="both")

def selecionar_modo(tipo):
    global modo
    modo = tipo
    mostrar_tela(tela_assuntos)

def voltar_menu():
    mostrar_tela(tela_menu)

def selecionar_assunto(assunto):
    global assunto_selecionado
    assunto_selecionado = assunto
    if modo == "iniciar":
        mostrar_pergunta()
        mostrar_tela(tela_pergunta)
    elif modo == "cadastrar":
        entry_pergunta.delete(0, "end")
        entry_resposta.delete(0, "end")
        lbl_status.configure(text="")
        mostrar_tela(tela_cadastro)

def mostrar_pergunta():
    cursor.execute("SELECT pergunta, resposta FROM perguntas WHERE assunto = %s", (assunto_selecionado,))
    resultados = cursor.fetchall()
    if resultados:
        pergunta, resposta = random.choice(resultados)
        lbl_pergunta.configure(text=pergunta)
        lbl_resposta.configure(text="")
        btn_ver_resposta.configure(state="normal")
        btn_ver_resposta._resposta = resposta
    else:
        lbl_pergunta.configure(text="Nenhuma pergunta cadastrada.")
        lbl_resposta.configure(text="")
        btn_ver_resposta.configure(state="disabled")

def ver_resposta():
    resposta = getattr(btn_ver_resposta, "_resposta", "")
    if resposta:
        lbl_resposta.configure(text=f"Resposta: {resposta}")

def salvar_pergunta():
    pergunta = entry_pergunta.get()
    resposta = entry_resposta.get()
    if pergunta and resposta:
        cursor.execute("INSERT INTO perguntas (pergunta, resposta, assunto) VALUES (%s, %s, %s)",
                       (pergunta, resposta, assunto_selecionado))
        conexao.commit()
        entry_pergunta.delete(0, "end")
        entry_resposta.delete(0, "end")
        lbl_status.configure(text="Pergunta cadastrada com sucesso!", text_color="green")
    else:
        lbl_status.configure(text="Preencha todos os campos.", text_color="red")

# Interface
root = ctk.CTk()
root.geometry("500x500")
root.title("Pense Rápido")
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")
btn_width = 250

# Tela Menu Principal
tela_menu = ctk.CTkFrame(root)
ctk.CTkLabel(tela_menu, text="Pense Rápido", font=ctk.CTkFont(size=24)).pack(pady=20)
ctk.CTkButton(tela_menu, text="Iniciar", width=btn_width, command=lambda: selecionar_modo("iniciar")).pack(pady=5)
ctk.CTkButton(tela_menu, text="Cadastrar", width=btn_width, command=lambda: selecionar_modo("cadastrar")).pack(pady=5)

# Tela de Assuntos
tela_assuntos = ctk.CTkFrame(root)
ctk.CTkLabel(tela_assuntos, text="Escolha o assunto:", font=ctk.CTkFont(size=20)).pack(pady=15)
assuntos = ["Programação", "Banco de Dados", "Manutenção de Software", "Análise de Dados"]
for assunto in assuntos:
    ctk.CTkButton(tela_assuntos, text=assunto, width=btn_width, command=lambda a=assunto: selecionar_assunto(a)).pack(pady=4)
ctk.CTkButton(tela_assuntos, text="Voltar", width=btn_width, command=voltar_menu).pack(pady=20)

# Tela de Pergunta (modo iniciar)
tela_pergunta = ctk.CTkFrame(root)
lbl_pergunta = ctk.CTkLabel(tela_pergunta, text="", wraplength=400, font=ctk.CTkFont(size=18))
lbl_pergunta.pack(pady=20)
btn_ver_resposta = ctk.CTkButton(tela_pergunta, text="Ver Resposta", width=btn_width, command=ver_resposta)
btn_ver_resposta.pack(pady=5)
lbl_resposta = ctk.CTkLabel(tela_pergunta, text="", font=ctk.CTkFont(size=16))
lbl_resposta.pack(pady=5)
ctk.CTkButton(tela_pergunta, text="Voltar", width=btn_width, command=lambda: mostrar_tela(tela_assuntos)).pack(pady=15)

# Tela de Cadastro (modo cadastrar)
tela_cadastro = ctk.CTkFrame(root)
ctk.CTkLabel(tela_cadastro, text="Nova Pergunta", font=ctk.CTkFont(size=20)).pack(pady=15)
entry_pergunta = ctk.CTkEntry(tela_cadastro, placeholder_text="Digite a pergunta")
entry_pergunta.pack(pady=5, ipadx=5, ipady=5)
entry_resposta = ctk.CTkEntry(tela_cadastro, placeholder_text="Digite a resposta")
entry_resposta.pack(pady=5, ipadx=5, ipady=5)
ctk.CTkButton(tela_cadastro, text="Salvar", width=btn_width, command=salvar_pergunta).pack(pady=10)
lbl_status = ctk.CTkLabel(tela_cadastro, text="")
lbl_status.pack(pady=2)
ctk.CTkButton(tela_cadastro, text="Voltar", width=btn_width, command=lambda: mostrar_tela(tela_assuntos)).pack(pady=10)

mostrar_tela(tela_menu)
root.mainloop()


