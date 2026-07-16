from dataclasses import dataclass
from datetime import datetime


@dataclass
class Tarefa:
    """Representa uma tarefa no sistema.

    Usamos dataclass para evitar escrever __init__ manualmente --
    o Python gera automaticamente o construtor, __repr__ e __eq__.
    """
    descricao: str                     # O texto descritivo da tarefa
    criada_em: datetime = datetime.now()  # Data/hora de criação (padrão: agora)
    concluida: bool = False            # Status: False = pendente, True = concluída
