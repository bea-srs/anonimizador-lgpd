import json
from dataclasses import FrozenInstanceError

import pytest

from anonimizador.nucleo.entidade import Entidade, TipoDado

json.dumps({"nome": "Ana", "idade": 30})
# '{"nome": "Ana", "idade": 30}'


def criar_entidade(**alteracoes):
    # Entidade válida de base. Cada teste muda só o campo que quer testar.
    dados = {
        "id": "1",
        "tipo": TipoDado.CPF,
        "valor": "529.982.247-25",
        "inicio": 4,
        "fim": 18,
    }
    dados.update(alteracoes)
    return Entidade(**dados)


# --- criação válida ---


def test_criacao_valida():
    e = criar_entidade()
    assert e.id == "1"
    assert e.tipo == TipoDado.CPF
    assert e.valor == "529.982.247-25"
    assert (e.inicio, e.fim) == (4, 18)


def test_opcionais_comecam_como_none():
    e = criar_entidade()
    assert e.origem is None
    assert e.contexto is None
    assert e.confianca is None


# --- criação inválida ---


@pytest.mark.parametrize(
    "inicio, fim, valor",
    [
        (-1, 13, "529.982.247-25"),  # início negativo (o tamanho até bate: 14)
        (5, 5, ""),  # início igual ao fim (o tamanho bate: 0)
        (4, 17, "529.982.247-25"),  # posições ocupam 13, o valor tem 14
    ],
)
def test_entidade_invalida_levanta_erro(inicio, fim, valor):
    with pytest.raises(ValueError):
        criar_entidade(inicio=inicio, fim=fim, valor=valor)


# --- imutabilidade ---


def test_entidade_e_imutavel():
    e = criar_entidade()
    with pytest.raises(FrozenInstanceError):
        e.valor = "outro"


# --- formato Json ---


def test_para_dict_vira_json():
    e = criar_entidade()
    texto = json.dumps(e.para_dict())
    assert '"cpf"' in texto
