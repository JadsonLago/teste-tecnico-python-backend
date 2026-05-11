"""Serviços de lógica de negócio para diagnóstico e feedback personalizado."""

from typing import List, Optional


def calcular_media_foco(niveis_foco: List[int]) -> float:
    """
    Calcula a média aritmética do nível de foco a partir de uma lista de valores.

    Args:
        niveis_foco: Lista de inteiros representando os níveis de foco (1 a 5).

    Returns:
        float: A média aritmética dos níveis de foco. Retorna 0.0 se a lista estiver vazia.
    """
    if not niveis_foco:
        return 0.0

    total: int = sum(niveis_foco)
    quantidade: int = len(niveis_foco)
    media: float = total / quantidade
    return media


def gerar_feedback_diagnostico(media_foco: float) -> str:
    """
    Gera uma mensagem de feedback personalizada com base na média do nível de foco.

    Aplica a 'Lógica Criativa' para retornar mensagens contextuais:
    - Média < 3: Sugere pausas mais longas e menos notificações.
    - Média entre 3 e 4 (inclusive): Mensagem de desempenho moderado com incentivo.
    - Média > 4: Mensagem de alto nível de produtividade.

    Args:
        media_foco: A média aritmética do nível de foco (valor entre 1 e 5).

    Returns:
        str: Mensagem de feedback personalizada.
    """
    if media_foco < 3:
        return (
            "Seu nível de foco está abaixo do esperado. "
            "Que tal experimentar pausas mais longas entre as sessões "
            "e reduzir o número de notificações para melhorar a concentração?"
        )
    elif media_foco > 4:
        return (
            "Excelente! Seu nível de foco está no topo. "
            "Continue mantendo essa alta produtividade e ritmo de trabalho!"
        )
    else:
        return (
            "Seu nível de foco está dentro do esperado. "
            "Com pequenos ajustes na rotina, você pode alcançar "
            "um desempenho ainda melhor. Continue assim!"
        )
