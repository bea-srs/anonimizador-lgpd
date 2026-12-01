from dataclasses import replace

from anonimizador.detectores.detector_cep import detectar_ceps
from anonimizador.detectores.detector_cpf import detectar_cpfs
from anonimizador.detectores.detector_data import detectar_datas_nascimento
from anonimizador.detectores.detector_email import detectar_emails
from anonimizador.detectores.detector_numero_tel import detectar_telefones
from anonimizador.nucleo.adaptador import adaptar_ocorrencias
from anonimizador.nucleo.entidade import Entidade, TipoDado

# Cada detector junto do tipo que ele produz.
# Para incluir um detector novo no futuro, basta somar uma linha aqui.
DETECTORES = [
    (detectar_cpfs, TipoDado.CPF),
    (detectar_emails, TipoDado.EMAIL),
    (detectar_telefones, TipoDado.NUMERO_TEL),
    (detectar_ceps, TipoDado.CEP),
    (detectar_datas_nascimento, TipoDado.DATA),
]


def reunir_entidades(texto: str) -> list[Entidade]:
    entidades = []

    # Rodar cada detector e converter o resultado em entidades
    for detectar, tipo in DETECTORES:
        ocorrencias = detectar(texto)  # chame o detector com o texto
        entidades.extend(adaptar_ocorrencias(ocorrencias, tipo))

    # Ordenar pela posição no texto
    entidades.sort(key=lambda entidade: entidade.inicio)

    # Renumerar os ids, já na ordem final
    return [
        replace(entidade, id=str(n)) for n, entidade in enumerate(entidades, start=1)
    ]
