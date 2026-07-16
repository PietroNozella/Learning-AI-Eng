import logging
from datetime import datetime

import storage
from models import Tarefa

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)

log = logging.getLogger(__name__)


def adicionar_tarefa(tarefas: list[dict[str, str]]) -> None:
    #Pede para o usuário digitar a tarefa
    #Cira um dicionário com a tarefa e a data de criação
    descricao = input("Digite a tarefa: ").strip()
    #Remove espaços extras com strip() e valida se não está vazia
    if not descricao:
        log.warning("Tentativa de adicionar tarefa vazia")
        print("Erro: a tarefa não pode estar vazia.")
        return
    tarefa = {
        "tarefa": descricao,
        "data_criacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tarefas.append(tarefa)
    storage.salvar(tarefas)
    log.info("Tarefa adicionada: %s", descricao)

def listar_tarefas(tarefas: list[dict[str, str]]) -> None:
    #Lista as tarefas existentes
    log.info("Listando %d tarefa(s)", len(tarefas))
    for tarefa in tarefas:
        print(f"{tarefa['tarefa']} - {tarefa['data_criacao']}")

def main() -> None:
    #Carrega as tarefas existentes
    tarefas = storage.carregar()
    log.info("Iniciando CLI de tarefas (%d carregadas)", len(tarefas))
    #Exibe o menu
    while True:
        print("\n1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            log.info("Encerrando...")
            break

if __name__ == "__main__":
    main()

