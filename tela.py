import tkinter as tk
import time
from colorama import init, Fore
init()

janela = tk.Tk()
janela.attributes("-fullscreen", False)
janela.title("Nd dms")
janela.geometry("300x300")

def fechar():
    for i in range(5, 0, -1):
        label.config(text=f"Faltam {i} segundos...")
        janela.update()
        time.sleep(1)
    janela.destroy()
    print(Fore.MAGENTA + "VOCÊ FECHOU O PROGAMA!!")
    

button = tk.Button(janela, text = "Fechar", command=fechar)
button.pack(pady=10)
button.place(x=250, y =270)

label = tk.Label(janela, text = "clique para iniciar a contagem!")
label.pack(pady=5)
label.place(x=10, y=272)

janela.mainloop()