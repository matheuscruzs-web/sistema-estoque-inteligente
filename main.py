import json
import os
from datetime import datetime

ARQUIVO = "produtos.json"
ARQUIVO_HISTORICO = "historico.json"

# Criar arquivo se não existir
if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w") as f:
        json.dump([], f)

# Função para carregar produtos
def carregar_produtos():
    with open(ARQUIVO, "r") as f:
        return json.load(f)

# Função para salvar produtos
def salvar_produtos(produtos):
    with open(ARQUIVO, "w") as f:
        json.dump(produtos, f, indent=4)

# Cadastrar produto
def cadastrar_produto():
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade inicial: "))
    minimo = int(input("Estoque mínimo: "))

    produtos = carregar_produtos()

    produto = {
        "nome": nome,
        "quantidade": quantidade,
        "minimo": minimo
    }

    produtos.append(produto)
    salvar_produtos(produtos)

    print("✅ Produto cadastrado com sucesso!")

# Listar produtos
def listar_produtos():
    produtos = carregar_produtos()

    if not produtos:
        print("📦 Nenhum produto cadastrado.")
        return

    print("\n📋 Lista de Produtos:")
    for i, p in enumerate(produtos, start=1):
        alerta = ""
        if p["quantidade"] <= p["minimo"]:
            alerta = " ⚠️ ESTOQUE BAIXO"

        print(f"{i}. {p['nome']} - Quantidade: {p['quantidade']} | Mínimo: {p['minimo']}{alerta}")

def entrada_estoque():
    produtos = carregar_produtos()

    listar_produtos()
    indice = int(input("Escolha o número do produto: ")) - 1

    if 0 <= indice < len(produtos):
        quantidade = int(input("Quantidade para adicionar: "))
        produtos[indice]["quantidade"] += quantidade

        registrar_movimentacao("entrada", produtos[indice]["nome"], quantidade)

        salvar_produtos(produtos)
        print("✅ Entrada registrada!")
    else:
        print("❌ Produto inválido!")

def saida_estoque():
    produtos = carregar_produtos()

    listar_produtos()
    indice = int(input("Escolha o número do produto: ")) - 1

    if 0 <= indice < len(produtos):
        quantidade = int(input("Quantidade para retirar: "))

        if produtos[indice]["quantidade"] >= quantidade:
            produtos[indice]["quantidade"] -= quantidade

            registrar_movimentacao("saida", produtos[indice]["nome"], quantidade)

            salvar_produtos(produtos)
            print("✅ Saída registrada!")
        else:
            print("❌ Estoque insuficiente!")
    else:
        print("❌ Produto inválido!")


def carregar_historico():
    with open(ARQUIVO_HISTORICO, "r") as f:
        return json.load(f)

def salvar_historico(historico):
    with open(ARQUIVO_HISTORICO, "w") as f:
        json.dump(historico, f, indent=4)

def registrar_movimentacao(tipo, nome, quantidade):
    historico = carregar_historico()

    movimentacao = {
        "tipo": tipo,
        "produto": nome,
        "quantidade": quantidade,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    historico.append(movimentacao)
    salvar_historico(historico)

def ver_historico():
    historico = carregar_historico()

    if not historico:
        print("📜 Nenhuma movimentação registrada.")
        return

    print("\n📜 Histórico de Movimentações:")
    for mov in historico:
        print(f"{mov['data']} - {mov['tipo'].upper()} - {mov['produto']} ({mov['quantidade']})")

# Menu
def menu():
    while True:
        print("\n=== SISTEMA DE ESTOQUE ===")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Entrada de estoque")
        print("4 - Saída de estoque")
        print("5 - Ver Histórico")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            entrada_estoque()
        elif opcao == "4":
            saida_estoque()
        elif opcao == "5":
            ver_historico()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("❌ Opção inválida!")
menu()
