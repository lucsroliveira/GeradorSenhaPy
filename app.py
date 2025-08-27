import tkinter as tk
from tkinter import messagebox
import random
import string

# Função para gerar a senha
def gerar_senha():
    try:
        tamanho = int(entry_tamanho.get())
        incluir_maiusculas = var_maiusculas.get()
        incluir_numeros = var_numeros.get()
        incluir_simbolos = var_simbolos.get()

        caracteres = string.ascii_lowercase  # sempre letras minúsculas

        if incluir_maiusculas:
            caracteres += string.ascii_uppercase
        if incluir_numeros:
            caracteres += string.digits
        if incluir_simbolos:
            caracteres += string.punctuation

        if not caracteres:
            messagebox.showwarning("Aviso", "Selecione pelo menos um tipo de caractere!")
            return

        senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
        entry_resultado.delete(0, tk.END)
        entry_resultado.insert(0, senha)
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido para o tamanho!")

# Função para copiar a senha
def copiar_senha():
    senha = entry_resultado.get()
    if senha:
        root.clipboard_clear()
        root.clipboard_append(senha)
        messagebox.showinfo("Copiado", "Senha copiada para a área de transferência!")

# Criando a janela principal
root = tk.Tk()
root.title("Gerador de Senhas Seguras")
root.geometry("400x300")
root.config(bg="#f0f0f0")

# Tamanho da senha
label_tamanho = tk.Label(root, text="Tamanho da senha:", bg="#f0f0f0", font=("Arial", 10))
label_tamanho.pack(pady=5)

entry_tamanho = tk.Entry(root, justify="center", font=("Arial", 12))
entry_tamanho.pack(pady=5)

# Opções
var_maiusculas = tk.BooleanVar()
var_numeros = tk.BooleanVar()
var_simbolos = tk.BooleanVar()

check_maiusculas = tk.Checkbutton(root, text="Incluir Letras Maiúsculas", variable=var_maiusculas, bg="#f0f0f0")
check_numeros = tk.Checkbutton(root, text="Incluir Números", variable=var_numeros, bg="#f0f0f0")
check_simbolos = tk.Checkbutton(root, text="Incluir Símbolos", variable=var_simbolos, bg="#f0f0f0")

check_maiusculas.pack()
check_numeros.pack()
check_simbolos.pack()

# Botão de gerar
btn_gerar = tk.Button(root, text="Gerar Senha", command=gerar_senha, bg="#4caf50", fg="white", font=("Arial", 12), width=15)
btn_gerar.pack(pady=10)

# Resultado
entry_resultado = tk.Entry(root, justify="center", font=("Arial", 14))
entry_resultado.pack(pady=5)

# Botão copiar
btn_copiar = tk.Button(root, text="Copiar Senha", command=copiar_senha, bg="#2196f3", fg="white", font=("Arial", 12), width=15)
btn_copiar.pack(pady=5)

# Iniciar app
root.mainloop()
