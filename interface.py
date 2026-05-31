import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime

ARQUIVO = "produtos.json"
ARQUIVO_HISTORICO = "historico.json"

# carregar produtos
def carregar_produtos():
    with open(ARQUIVO, "r") as f:
        return json.load(f)

# salvar produtos
def salvar_produtos(produtos):
    with open(ARQUIVO, "w") as f:
        json.dump(produtos, f, indent=4)

#função de histórico
def carregar_historico():
    with open(ARQUIVO_HISTORICO, "r") as f:
        return json.load(f)

def salvar_historico(historico):
    with open(ARQUIVO_HISTORICO, "w") as f:
        json.dump(historico, f, indent=4)

def registrar_movimentacao(tipo, nome, quantidade):
    historico = carregar_historico()

    historico.append({
        "tipo": tipo,
        "produto": nome,
        "quantidade": quantidade,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    })

    salvar_historico(historico)



# cadastrar produto
def cadastrar():
    nome = entry_nome.get()
    quantidade = int(entry_quantidade.get())
    minimo = int(entry_minimo.get())

    produtos = carregar_produtos()

    produtos.append({
        "nome": nome,
        "quantidade": quantidade,
        "minimo": minimo
    })

    salvar_produtos(produtos)

    messagebox.showinfo("Sucesso", "Produto cadastrado!")

    entry_nome.delete(0, tk.END)
    entry_quantidade.delete(0, tk.END)
    entry_minimo.delete(0, tk.END)

# listar produtos
def listar():
    produtos = carregar_produtos()
    lista.delete(0, tk.END)

    for p in produtos:
        texto = f"{p['nome']} - Qtd: {p['quantidade']} | Min: {p['minimo']}"
        if p["quantidade"] <= p["minimo"]:
            texto += " ⚠️"
        lista.insert(tk.END, texto)
def entrada():
    try:
        selecionado = lista.get(lista.curselection())
        nome = selecionado.split(" - ")[0]

        quantidade = int(entry_mov.get())

        produtos = carregar_produtos()

        for p in produtos:
            if p["nome"] == nome:
                p["quantidade"] += quantidade
                registrar_movimentacao("entrada", nome, quantidade)

        salvar_produtos(produtos)
        listar()
        messagebox.showinfo("Sucesso", "Entrada realizada!")

    except:
        messagebox.showerror("Erro", "Selecione um produto e insira quantidade válida")


def saida():
    try:
        selecionado = lista.get(lista.curselection())
        nome = selecionado.split(" - ")[0]

        quantidade = int(entry_mov.get())

        produtos = carregar_produtos()

        for p in produtos:
            if p["nome"] == nome:
                if p["quantidade"] >= quantidade:
                    p["quantidade"] -= quantidade
                    registrar_movimentacao("saida", nome, quantidade)
                else:
                    messagebox.showerror("Erro", "Estoque insuficiente")
                    return

        salvar_produtos(produtos)
        listar()
        messagebox.showinfo("Sucesso", "Saída realizada!")

    except:
        messagebox.showerror("Erro", "Selecione um produto e insira quantidade válida")


def ver_historico():
    historico = carregar_historico()
    lista.delete(0, tk.END)

    if not historico:
        lista.insert(tk.END, "Nenhuma movimentação registrada.")
        return

    for mov in historico:
        texto = f"{mov['data']} - {mov['tipo']} - {mov['produto']} ({mov['quantidade']})"
        lista.insert(tk.END, texto)
# janela
janela = tk.Tk()
janela.title("Sistema de Estoque")

frame = tk.Frame(janela, padx=20, pady=20)
frame.pack()

# campos
tk.Label(frame, text="Nome").grid(row=1, column=0, sticky="w")
entry_nome = tk.Entry(frame)
entry_nome.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame, text="Quantidade").grid(row=2, column=0, sticky="w")
entry_quantidade = tk.Entry(frame)
entry_quantidade.grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame, text="Mínimo").grid(row=3, column=0, sticky="w")
entry_minimo = tk.Entry(frame)
entry_minimo.grid(row=3, column=1, padx=5, pady=5)

tk.Label(frame, text="Movimentação").grid(row=4, column=0, sticky="w")
entry_mov = tk.Entry(frame)
entry_mov.grid(row=4, column=1, padx=5, pady=5)

# botões
tk.Button(frame, text="Cadastrar", width=15, command=cadastrar).grid(row=5, column=0, pady=5)
tk.Button(frame, text="Listar", width=15, command=listar).grid(row=5, column=1, pady=5)

tk.Button(frame, text="Entrada", width=15, command=entrada).grid(row=6, column=0, pady=5)
tk.Button(frame, text="Saída", width=15, command=saida).grid(row=6, column=1, pady=5)

tk.Button(frame, text="Histórico", width=32, command=ver_historico).grid(row=7, column=0, columnspan=2, pady=5)

# lista
lista = tk.Listbox(frame, width=60, height=10)
lista.grid(row=8, column=0, columnspan=2, pady=10)

for i in range(2):
    frame.grid_columnconfigure(i, weight=1)

janela.mainloop()