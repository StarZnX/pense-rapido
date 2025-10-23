import customtkinter as ctk
from PIL import Image
from tkinter import messagebox
import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="test"
)
cursor = conexao.cursor()

def toggle_fullscreen(event=None): 
    fs = root.attributes("-fullscreen")
    root.attributes("-fullscreen", not fs)

def criar_tooltip(widget, texto):
    tooltip = ctk.CTkLabel(root, text=texto, fg_color="gray25",
                           text_color="white", corner_radius=5, font=("Arial", 12))

    def mostrar_tooltip(event):
        tooltip.place(x=event.x_root - root.winfo_rootx() + 15,
                      y=event.y_root - root.winfo_rooty() + 15)

    def esconder_tooltip(event):
        tooltip.place_forget()

    widget.bind("<Enter>", mostrar_tooltip)
    widget.bind("<Leave>", esconder_tooltip)

def tela_login():
    global frame_login, button_login, button_cadastro, entry_cpf, entry_senha

    for widget in root.winfo_children():
        widget.destroy()

    frame_login = ctk.CTkFrame(root, fg_color="white", width=420, height=400, corner_radius=10, bg_color="white")
    frame_login.place(relx=0.5, rely=0.5, anchor="center")

    button_cadastro = ctk.CTkButton(frame_login, text="Cadastrar",
                                    width=80, height=40, font=("Arial", 13), fg_color="transparent", bg_color="transparent",
                                    text_color="#1E3A5F", hover_color="white", command=cadastrar)
    button_cadastro.place(relx=0.69, rely=0.68)

    logo = ctk.CTkImage(light_image=Image.open("senac-seeklogo.png"), size=(140, 100))
    logo_label = ctk.CTkLabel(frame_login, image=logo, text="", fg_color="white")
    logo_label.place(relx=0.5, rely=0.15, anchor="center")

    text_lockout = ctk.CTkLabel(frame_login, text="Bem vindo(a) ao Senac Lockout!",
                                text_color="#1F4E79", font=("Arial", 16), fg_color="white")
    text_lockout.place(relx=0.5, rely=0.32, anchor="center")

    entry_cpf = ctk.CTkEntry(frame_login, placeholder_text="Digite seu CPF...",
                             width=300, height=40, font=("Arial", 14), border_color="#1E3A5F",
                             fg_color="white", placeholder_text_color="#1E3A5F")
    entry_cpf.place(relx=0.5, rely=0.50, anchor="center")

    entry_senha = ctk.CTkEntry(frame_login, placeholder_text="Digite sua senha...",
                               show="*", width=300, height=40, font=("Arial", 14), border_color="#1E3A5F",
                               fg_color="white", placeholder_text_color="#1E3A5F")
    entry_senha.place(relx=0.5, rely=0.63, anchor="center")

    def login():
        cpf = entry_cpf.get().strip()
        senha = entry_senha.get().strip()

        if not cpf or not senha:
            messagebox.showwarning("Campos obrigatórios", "Por favor, preencha todos os campos!")
        else:
            try:
                cursor.execute("SELECT * FROM usuarios WHERE cpf = %s AND senha = %s", (cpf, senha))
                resultado = cursor.fetchone()

                if resultado:
                    messagebox.showinfo("Login bem-sucedido", f"Bem-vindo ao sistema, {resultado[2]}!")
                    tela()
                else:
                    messagebox.showerror("Erro", "CPF ou senha incorretos!")
            except mysql.connector.Error as err:
                messagebox.showerror("Erro no banco", f"Erro: {err}")


    button_login = ctk.CTkButton(frame_login, text="Entrar",
                                 width=300, height=40, font=("Arial", 14),
                                 fg_color="#1F4E79", hover_color="#163758", command=login)
    button_login.place(relx=0.5, rely=0.80, anchor="center")

def cadastrar():
    entry_cpf.place_forget()
    entry_senha.place_forget()
    button_login.place_forget()
    button_cadastro.place_forget()

    button_voltar = ctk.CTkButton(frame_login, text="Logar",
                                  width=80, height=40, font=("Arial", 13),
                                  fg_color="transparent", bg_color="transparent",
                                  text_color="#1E3A5F", hover_color="white",
                                  command=tela_login)
    button_voltar.place(relx=0.7, rely=0.72)

    entry_cpf1 = ctk.CTkEntry(frame_login, placeholder_text="Digite seu CPF...",
                              width=300, height=40, font=("Arial", 14), border_color="#1E3A5F",
                              fg_color="white", placeholder_text_color="#1E3A5F")
    entry_cpf1.place(relx=0.5, rely=0.44, anchor="center")

    entry_senha1 = ctk.CTkEntry(frame_login, placeholder_text="Digite sua senha...",
                                show="*", width=300, height=40, font=("Arial", 14), border_color="#1E3A5F",
                                fg_color="white", placeholder_text_color="#1E3A5F")
    entry_senha1.place(relx=0.5, rely=0.56, anchor="center")

    entry_nome = ctk.CTkEntry(frame_login, placeholder_text="Digite seu nome...",
                              width=300, height=40, font=("Arial", 14), border_color="#1E3A5F",
                              fg_color="white", placeholder_text_color="#1E3A5F")
    entry_nome.place(relx=0.5, rely=0.68, anchor="center")

    def cadastro():
        cpf = entry_cpf1.get().strip()
        senha = entry_senha1.get().strip()
        nome = entry_nome.get().strip()

        if not cpf or not senha or not nome:
            messagebox.showwarning("Campos obrigatórios", "Por favor, preencha todos os campos!")
        else:
            try:
                cursor.execute("SELECT * FROM usuarios WHERE cpf = %s", (cpf,))
                usuario_existente = cursor.fetchone()
                if usuario_existente:
                    messagebox.showwarning("Erro", "Este CPF já está cadastrado!")
                else:
                    cursor.execute("INSERT INTO usuarios (cpf, senha, nome) VALUES (%s, %s, %s)", (cpf, senha, nome))
                    conexao.commit()
                    messagebox.showinfo("Cadastro realizado", "Cadastro realizado com sucesso!")
                    tela_login()
            except mysql.connector.Error as err:
                messagebox.showerror("Erro", f"Erro ao realizar o cadastro: {err}")

    button_cadastrar = ctk.CTkButton(frame_login, text="Cadastrar",
                                     width=300, height=40, font=("Arial", 14),
                                     fg_color="#1F4E79", hover_color="#163758", command=cadastro)
    button_cadastrar.place(relx=0.5, rely=0.84, anchor="center")

def tela():
    for widget in root.winfo_children():
        widget.destroy()

    frame_ = ctk.CTkFrame(root, fg_color="white", width=800, height=700, corner_radius=10, bg_color="white")
    frame_.place(relx=0.5, rely=0.5, anchor="center")

    header_frame = ctk.CTkFrame(root, fg_color="#1F4E79", height=80, corner_radius=0)
    header_frame.pack(side="top", fill="x")

    logo = ctk.CTkImage(light_image=Image.open("senac_logo_branco.png"), size=(60, 45))
    btt = ctk.CTkButton(header_frame, image=logo, text="", fg_color="transparent", hover_color="#1F4E79", command=tela_login)
    btt.place(x=5, y=13, anchor="nw")
    criar_tooltip(btt, "Voltar à página inicial do Senac Lockout")

    title_label = ctk.CTkLabel(header_frame, text="Gerenciamento de Chaves",
                               text_color="white", fg_color="transparent", font=("Futura Heavy", 24))
    title_label.place(relx=0.5, rely=0.5, anchor="center")

    img1 = ctk.CTkImage(light_image=Image.open("key.png"), size=(80, 80))
    txt2 = ctk.CTkLabel(frame_, text="Empréstimos", text_color="#1F4E79", fg_color="transparent", bg_color="transparent", font=("Arial", 22))
    txt2.place(relx=0.5, rely=0.60, anchor="center")
    btt2 = ctk.CTkButton(frame_, image=img1, text="", fg_color="transparent", hover_color="gray90", command=emprestimo)
    btt2.place(relx=0.5, rely=0.5, anchor="center")

    img2 = ctk.CTkImage(light_image=Image.open("agenda.png").convert("RGBA"), size=(80, 80))
    txt3 = ctk.CTkLabel(frame_, text="Reserva", text_color="#1F4E79", fg_color="transparent", bg_color="transparent", font=("Arial", 22))
    txt3.place(relx=0.10, rely=0.60, anchor="center")
    btt3 = ctk.CTkButton(frame_, image=img2, text="", fg_color="transparent", hover_color="gray90", command=reserva)
    btt3.place(relx=0.10, rely=0.5, anchor="center")

    img3 = ctk.CTkImage(light_image=Image.open("file.png").convert("RGBA"), size=(80, 80))
    txt4 = ctk.CTkLabel(frame_, text="Histórico", text_color="#1F4E79", fg_color="transparent", bg_color="transparent", font=("Arial", 22))
    txt4.place(relx=0.91, rely=0.60, anchor="center")
    btt4 = ctk.CTkButton(frame_, image=img3, text="", fg_color="transparent", hover_color="gray90", command=agenda)
    btt4.place(relx=0.91, rely=0.5, anchor="center")

def reserva():
    def confirmar():
        print
    def cancelar():
        print()

    for widget in root.winfo_children():
        widget.destroy()

    frame_ = ctk.CTkFrame(root, fg_color="white", width=800, height=700, corner_radius=10, bg_color="white")
    frame_.place(relx=0.5, rely=0.5, anchor="center")

    header_frame = ctk.CTkFrame(root, fg_color="#1F4E79", height=80, corner_radius=0)
    header_frame.pack(side="top", fill="x")

    logo = ctk.CTkImage(light_image=Image.open("senac_logo_branco.png"), size=(60, 45))
    btt = ctk.CTkButton(header_frame, image=logo, text="", fg_color="transparent", hover_color="#1F4E79", command=tela)
    btt.place(x=5, y=13, anchor="nw")
    criar_tooltip(btt, "Voltar à página de Gerenciamento de Chaves")

    title_label = ctk.CTkLabel(header_frame, text="Reserva",
                               text_color="white", fg_color="transparent", font=("Futura Heavy", 24))
    title_label.place(relx=0.5, rely=0.5, anchor="center")

    label_chave = ctk.CTkLabel(frame_, text="Selecione a chave", font=("Arial", 16))
    label_chave.pack(pady=(10, 4))

    combo_chave = ctk.CTkComboBox(frame_, values=["1", "2", "3", "4"],
                                font=("Arial", 14), width=300, height=40)
    combo_chave.set("1")
    combo_chave.pack(pady=(0, 10))

    entry_data = ctk.CTkEntry(frame_, placeholder_text="Data da reserva (ex: 23/10/2025)",
                            width=300, height=40, font=("Arial", 14),
                            fg_color="white",)
    entry_data.pack(pady=8)

    frame_horarios = ctk.CTkFrame(frame_, fg_color="transparent")
    frame_horarios.pack(pady=8)

    entry_inicio = ctk.CTkEntry(frame_horarios, width=140, height=40, font=("Arial", 14),
                                fg_color="white",
                                placeholder_text="Horário de início")
    entry_inicio.grid(row=0, column=0, padx=10)

    entry_termino = ctk.CTkEntry(frame_horarios, width=140, height=40, font=("Arial", 14),
                                fg_color="white",
                                placeholder_text="Horário de término")
    entry_termino.grid(row=0, column=1, padx=10)

    frame_botoes = ctk.CTkFrame(frame_)
    frame_botoes.pack(pady=15)

    btn_confirmar = ctk.CTkButton(frame_botoes, text="Confirmar Reserva", fg_color="#1F4E79",
                                font=("Arial", 14), width=100, height=35,
                                command=confirmar)
    btn_confirmar.grid(row=0, column=0, padx=10)

    btn_cancelar = ctk.CTkButton(frame_botoes, text="Cancelar", font=("Arial", 14),
                                width=100, height=35, fg_color="gray",
                                command=cancelar)
    btn_cancelar.grid(row=0, column=1, padx=10)

def emprestimo():
    def confirmar():
        print
    def cancelar():
        print()

    for widget in root.winfo_children():
        widget.destroy()

    frame_ = ctk.CTkFrame(root, fg_color="white", width=800, height=700, corner_radius=10, bg_color="white")
    frame_.place(relx=0.5, rely=0.5, anchor="center")

    header_frame = ctk.CTkFrame(root, fg_color="#1F4E79", height=80, corner_radius=0)
    header_frame.pack(side="top", fill="x")

    logo = ctk.CTkImage(light_image=Image.open("senac_logo_branco.png"), size=(60, 45))
    btt = ctk.CTkButton(header_frame, image=logo, text="", fg_color="transparent", hover_color="#1F4E79", command=tela)
    btt.place(x=5, y=13, anchor="nw")
    criar_tooltip(btt, "Voltar à página de Gerenciamento de Chaves")

    title_label = ctk.CTkLabel(header_frame, text="Emprestimo",
                               text_color="white", fg_color="transparent", font=("Futura Heavy", 24))
    title_label.place(relx=0.5, rely=0.5, anchor="center")

    label_chave = ctk.CTkLabel(frame_, text="Selecione a chave", font=("Arial", 16))
    label_chave.pack(pady=(10, 4))

    combo_chave = ctk.CTkComboBox(frame_, values=["1", "2", "3", "4"],
                                font=("Arial", 14), width=300, height=40)
    combo_chave.set("1")
    combo_chave.pack(pady=(0, 10))
    
    frame_horarios = ctk.CTkFrame(frame_, fg_color="transparent")
    frame_horarios.pack(pady=8)

    entry_inicio = ctk.CTkEntry(frame_horarios, width=140, height=40, font=("Arial", 14),
                                fg_color="white",
                                placeholder_text="Horário de início")
    entry_inicio.grid(row=0, column=0, padx=10)

    entry_termino = ctk.CTkEntry(frame_horarios, width=140, height=40, font=("Arial", 14),
                                fg_color="white",
                                placeholder_text="Horário de término")
    entry_termino.grid(row=0, column=1, padx=10)

    frame_botoes = ctk.CTkFrame(frame_)
    frame_botoes.pack(pady=15)

    btn_confirmar = ctk.CTkButton(frame_botoes, text="Confirmar Reserva", fg_color="#1F4E79",
                                font=("Arial", 14), width=100, height=35,
                                command=confirmar)
    btn_confirmar.grid(row=0, column=0, padx=10)

    btn_cancelar = ctk.CTkButton(frame_botoes, text="Cancelar", font=("Arial", 14),
                                width=100, height=35, fg_color="gray",
                                command=cancelar)
    btn_cancelar.grid(row=0, column=1, padx=10)


def agenda():
    for widget in root.winfo_children():
        widget.destroy()

    frame_ = ctk.CTkFrame(root, fg_color="white", width=800, height=700, corner_radius=10, bg_color="white")
    frame_.place(relx=0.5, rely=0.5, anchor="center")

    header_frame = ctk.CTkFrame(root, fg_color="#1F4E79", height=80, corner_radius=0)
    header_frame.pack(side="top", fill="x")

    logo = ctk.CTkImage(light_image=Image.open("senac_logo_branco.png"), size=(60, 45))
    btt = ctk.CTkButton(header_frame, image=logo, text="", fg_color="transparent", hover_color="#1F4E79", command=tela)
    btt.place(x=5, y=13, anchor="nw")
    criar_tooltip(btt, "Voltar à página de Gerenciamento de Chaves")

    title_label = ctk.CTkLabel(header_frame, text="Historico",
                               text_color="white", fg_color="transparent", font=("Futura Heavy", 24))
    title_label.place(relx=0.5, rely=0.5, anchor="center")

root = ctk.CTk()
root.title("Senac Lockout")
root.geometry("1920x1080")
root.attributes("-fullscreen", False)
root.iconbitmap("senac-seeklogo.ico")
root._set_appearance_mode("light")
root.config(bg="white")
root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))

tela_login()
root.mainloop()
