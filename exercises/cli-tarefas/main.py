import json
import os
from datetime import datetime

ARQUIVO_TAREFAS = "tarefas.json"

def carregar_tarefas():
    # Carrega as tarefas do arquivo JSON, caso exista
    if os.path.exists(ARQUIVO_TAREFAS):
        with open(ARQUIVO_TAREFAS, "r") as arquivo:
            return json.load(arquivo)
    return []

def salvar_tarefas(tarefas):
    # Salva as tarefas no arquivo JSON
    with open(ARQUIVO_TAREFAS, "w") as arquivo:
        json.dump(tarefas, arquivo)

def adicionar_tarefa(tarefas):
    #Pede para o usuário digitar a tarefa
    #Cira um dicionário com a tarefa e a data de criação
    tarefa = input("Digite a tarefa: ")
    tarefa = {
        "tarefa": tarefa,
        "data_criacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)

def listar_tarefas(tarefas):
    #Lista as tarefas existentes
    for tarefa in tarefas:
        print(f"{tarefa['tarefa']} - {tarefa['data_criacao']}")

def main():
    #Carrega as tarefas existentes
    tarefas = carregar_tarefas()
    #Exibe o menu
    while True:
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            break

if __name__ == "__main__":
    main()

