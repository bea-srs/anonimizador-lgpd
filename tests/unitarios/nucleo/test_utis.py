import pytest

from nucleo.utils import extrair_digitos, todos_digitos_iguais


@pytest.mark.parametrize("sequencia", ["00000000000", "11111111111", "99999999"])
def test_todos_digitos_iguais_verdadeiro(sequencia):
    assert todos_digitos_iguais(sequencia) is True


@pytest.mark.parametrize("sequencia", ["03393226088", "11111111112", ""])
def test_todos_digitos_iguais_falso(sequencia):
    assert todos_digitos_iguais(sequencia) is False


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("portador(a) do CPF nº 113.224.678-46", "11322467846"),
        ("contato: (11) 99123-4567", "11991234567"),
        ("cep: 04578-999", "04578999"),
    ],
)
def test_extrair_digitados(texto, esperado):
    assert extrair_digitos(texto) == esperado
