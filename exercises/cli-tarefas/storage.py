import json
import os
from typing import cast

ARQUIVO_TAREFAS = "tarefas.json"

def carregar() -> list[dict[str, str]]:
    # Carrega as tarefas do arquivo JSON, caso exista
    if os.path.exists(ARQUIVO_TAREFAS):
        with open(ARQUIVO_TAREFAS, "r") as arquivo:
            dados: list[dict[str, str]] = json.load(arquivo)
            return dados
    return []

def salvar(tarefas: list[dict[str, str]]) -> None:
    # Salva as tarefas no arquivo JSON
    with open(ARQUIVO_TAREFAS, "w") as arquivo:
        json.dump(tarefas, arquivo)
