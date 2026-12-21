from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from aurora.reservas import reservar_area


def criar_agente(modelo: str) -> Agent:
    reservas = Agent(
        name="especialista_reservas",
        model=modelo,
        description="Atende pedidos de reserva de áreas comuns.",
        instruction=(
            "Para reservar, chame reservar_area com o ID da área e a data AAAA-MM-DD. "
            "Use quadra para a quadra poliesportiva, salao-de-festas para o salão "
            "de festas e churrasqueira para a churrasqueira. "
            "Se faltar a área ou a data, pergunte ao morador. "
            "Relate o resultado da ferramenta em português. Só confirme uma reserva "
            "se o status for reservada. Para data_ocupada, informe que a data está "
            "ocupada. Para aguardando_confirmacao, informe que a reserva depende "
            "da confirmação do aplicativo. Para confirmacao_negada, informe "
            "que a reserva não foi criada."
        ),
        tools=[FunctionTool(reservar_area)],
    )

    return Agent(
        name="assistente_aurora",
        model=modelo,
        instruction=(
            "Você atende os moradores do Residencial Aurora em português. "
            "Encaminhe pedidos de reserva para especialista_reservas."
        ),
        sub_agents=[reservas],
    )
