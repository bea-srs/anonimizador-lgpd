import pytest

from nucleo.decisao import Decisoes, TipoAcao, decidir


def acoes(decisoes, ids):
    # Chama decidir para cada id e devolve a lista de ações, para comparar de uma vez
    return [decidir(i, decisoes) for i in ids]


# --- precedência ---


# Roda 4 vezes, uma para cada ação do enum (inclui MANTER)
@pytest.mark.parametrize("acao", list(TipoAcao))
def test_so_todas(acao):
    # Só escolha para todas: qualquer id recebe a mesma ação
    decisoes = Decisoes(para_todas=acao)
    assert acoes(decisoes, ["1", "2", "3"]) == [acao] * 3


def test_so_uma():
    # Só escolha individual: o "1" tem escolha própria, o "2" cai no padrão
    decisoes = Decisoes(por_id={"1": TipoAcao.ANONIMIZAR})
    assert acoes(decisoes, ["1", "2"]) == [TipoAcao.ANONIMIZAR, TipoAcao.MASCARAR]


def test_uma_e_todas():
    # A individual vence a geral. Uso PSEUDONIMIZAR como "todas" (e não
    # MASCARAR) para o teste distinguir "escolha para todas" de "padrão".
    decisoes = Decisoes(
        para_todas=TipoAcao.PSEUDONIMIZAR,
        por_id={"4": TipoAcao.MANTER},
    )
    assert acoes(decisoes, ["1", "2", "3", "4"]) == [
        TipoAcao.PSEUDONIMIZAR,
        TipoAcao.PSEUDONIMIZAR,
        TipoAcao.PSEUDONIMIZAR,
        TipoAcao.MANTER,
    ]


def test_nenhuma():
    # Sem escolha nenhuma: padrão seguro, nunca MANTER
    decisoes = Decisoes()
    assert acoes(decisoes, ["1", "2", "3"]) == [TipoAcao.MASCARAR] * 3


# --- imutabilidade ---


def test_por_id_nao_pode_ser_alterado():
    # Furo 1: alterar o dicionário de dentro do objeto.
    # Só passa se o campo for o MappingProxyType (somente leitura)
    decisoes = Decisoes(por_id={"1": TipoAcao.MASCARAR})
    with pytest.raises(TypeError):
        decisoes.por_id["1"] = TipoAcao.MANTER


def test_alterar_original_nao_afeta_decisoes():
    # Furo 2: alterar o dicionário original depois de criar o Decisoes.
    # Só passa por causa do dict(...) do __post_init__ (a cópia
    original = {"6": TipoAcao.MANTER}
    decisoes = Decisoes(por_id=original)
    original["6"] = TipoAcao.ANONIMIZAR  # muda uma escolha que já existia
    # Continua MANTER. Não coincide com o padrão (MASCARAR), então não é sorte
    assert decidir("6", decisoes) == TipoAcao.MANTER
