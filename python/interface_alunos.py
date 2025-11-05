import tkinter as tk
from tkinter import ttk
import json

ARQUIVO = "alunos.json"

def calcular_media(np1, np2):
    return (np1 * 4 + np2 * 6) / 10

def carregar_dados():
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def criar_cartao(frame, aluno):
    np1 = aluno["np1"]
    np2 = aluno["np2"]
    media = calcular_media(np1, np2)

    box = ttk.Frame(frame, padding=10, relief="solid", borderwidth=1)
    box.pack(fill="x", pady=5)

    lbl_nome = ttk.Label(box, text=f"Aluno: {aluno['nome']}", font=("Arial", 12, "bold"))
    lbl_nome.pack(anchor="w")

    lbl_notas = ttk.Label(box, text=f"NP1: {np1:.2f} | NP2: {np2:.2f} | Média: {media:.2f}", font=("Arial", 10))
    lbl_notas.pack(anchor="w")

    status = "Aprovado" if media >= 7 else "Reprovado"
    cor = "green" if media >= 7 else "red"

    lbl_status = ttk.Label(box, text=status, font=("Arial", 11, "bold"), foreground=cor)
    lbl_status.pack(anchor="w")

def main():
    dados = carregar_dados()

    root = tk.Tk()
    root.title("Resultado dos Alunos")
    root.geometry("400x450")

    canvas = tk.Canvas(root)
    scroll = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    frame = ttk.Frame(canvas)

    frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0,0), window=frame, anchor="nw")
    canvas.configure(yscrollcommand=scroll.set)

    canvas.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    for aluno in dados:
        criar_cartao(frame, aluno)

    root.mainloop()

if __name__ == "__main__":
    main()