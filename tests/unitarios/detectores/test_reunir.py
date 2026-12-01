from anonimizador.detectores.reunir import reunir_entidades
from anonimizador.nucleo.entidade import TipoDado

# Um texto com os 5 tipos de dado, já na ordem em que aparecem
TEXTO_COMPLETO = (
    "CPF 529.982.247-25, e-mail ana@exemplo.com, tel (11) 91234-5678, "
    "CEP 01310-100, nascimento 15/05/1990."
)

# --- ordem por posição ---


def test_ordem_segue_a_posicao_no_texto():
    # O e-mail vem ANTES do CPF. Se o sort falhasse, a lista sairia
    # agrupada por detector (CPF primeiro, porque está antes em DETECTORES).
    texto = "E-mail ana@exemplo.com e CPF 529.982.247-25"
    entidades = reunir_entidades(texto)
    assert [e.tipo for e in entidades] == [TipoDado.EMAIL, TipoDado.CPF]


# --- ids ---


def test_ids_unicos_e_sequenciais():
    texto = "ana@exemplo.com, 529.982.247-25 e 01310-100"
    entidades = reunir_entidades(texto)
    assert [e.id for e in entidades] == ["1", "2", "3"]


# --- posições ---


def test_posicoes_apontam_para_o_trecho_correto():
    entidades = reunir_entidades(TEXTO_COMPLETO)
    for e in entidades:
        assert TEXTO_COMPLETO[e.inicio : e.fim] == e.valor


# --- todos os detectores ligados ---


def test_todos_os_tipos_sao_detectados():
    entidades = reunir_entidades(TEXTO_COMPLETO)
    # set(TipoDado) = todos os membros do enum. Se esquecer uma linha em
    # DETECTORES, falta um tipo aqui e o teste acusa.
    assert {e.tipo for e in entidades} == set(TipoDado)
    # len garante que nenhum detector devolveu entidade a mais
    assert len(entidades) == 5


# --- texto vazio ---


def test_texto_vazio():
    assert reunir_entidades("") == []
