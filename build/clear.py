import tkinter as tk
from tkinter import messagebox
import subprocess
import os

CAMINHO_BAT = r'C:\Users\Aluno\Documents\Edu\build\clear.bat'

def executar_bat():
    if os.path.exists(CAMINHO_BAT):
        try:
            subprocess.run([CAMINHO_BAT], shell=True)
            messagebox.showinfo("Concluído", "Arquivo .bat executado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar o arquivo .bat:\n{e}")
    else:
        messagebox.showerror("Erro", "Arquivo .bat não encontrado!")

# Criar janela principal
janela = tk.Tk()
janela.title("Limpador de Arquivos Temporários")
janela.geometry("300x150")

# Botão para executar
botao = tk.Button(janela, text="Executar Limpeza", command=executar_bat, bg="green", fg="white", font=("Arial", 12))
botao.pack(pady=40)

# Rodar a interface
janela.mainloop()

