from anonimizador.nucleo.deteccao import Ocorrencia
from anonimizador.nucleo.entidade import Entidade
from anonimizador.nucleo.tipo_dados import TipoDado


def adaptar_ocorrencias(
    ocorrencias: list[Ocorrencia],
    tipo: TipoDado,
    inicial: int = 1,
) -> list[Entidade]:
    # Converte as tuplas (valor, início, fim) de um detector em Entidades.
    # O tipo vem de fora porque a tupla não sabe de que dado ela é.
    entidades = []  # lista no plural
    numero = inicial  # contador usado para gerar o id de cada entidade

    # Cada ocorrência tem 3 itens, então o for já separa os 3 de uma vez
    for valor, inicio, fim in ocorrencias:
        # id vira texto porque a Entidade declara id: str.
        # origem, contexto e confianca ficam de fora: já valem None por padrão.
        entidade = Entidade(str(numero), tipo, valor, inicio, fim)  # item no singular
        entidades.append(entidade)
        numero += 1

    return entidades
