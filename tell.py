import tkinter as tk
import time

janela = tk.Tk()
janela.title("Bete")
janela.geometry("1920x1080")

def logar():
    janela.update()
    janel = tk.Tk()
    janel.title("Logar")
    janel.geometry("300x300")
    label = tk.Label(janel, text="Oi")
    label.pack(pady=20)
    button = tk.Button(janel, text = "Fechar", command= janel.destroy)
    button.pack(pady=10)
    button.place(x=250, y =270)




login = tk.Button(janela, text="Login", command=logar)
login.pack(pady=10)

registrar = tk.Button(janela, text="Registro", command=logar)
registrar.pack(pady=10)


janela.mainloop()