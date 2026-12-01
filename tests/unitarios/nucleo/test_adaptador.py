from anonimizador.detectores.detector_cpf import detectar_cpfs
from anonimizador.nucleo.adaptador import adaptar_ocorrencias
from anonimizador.nucleo.tipo_dados import TipoDado

# --- ids ---


def test_ids_em_sequencia():
    # Três ocorrências escritas à mão: (valor, início, fim)
    ocorrencias = [("a", 0, 1), ("b", 2, 3), ("c", 4, 5)]
    entidades = adaptar_ocorrencias(ocorrencias, TipoDado.CPF)
    # List comprehension: monta uma lista só com o id de cada entidade
    assert [e.id for e in entidades] == ["1", "2", "3"]


def test_id_inicial_personalizado():
    entidades = adaptar_ocorrencias([("a", 0, 1)], TipoDado.CPF, inicial=10)
    assert entidades[0].id == "10"


# --- tipo e posições ---


def test_tipo_e_aplicado_a_todas_as_entidades():
    ocorrencias = [("a", 0, 1), ("b", 2, 3)]
    entidades = adaptar_ocorrencias(ocorrencias, TipoDado.EMAIL)
    assert all(e.tipo == TipoDado.EMAIL for e in entidades)


def test_posicoes_apontam_para_o_trecho_correto():
    # Usa um detector de verdade, para o teste refletir o uso real
    texto = "Cadastro ID99-033.932.260-88 e segundo 529.982.247-25."
    ocorrencias = detectar_cpfs(texto)
    entidades = adaptar_ocorrencias(ocorrencias, TipoDado.CPF)
    assert len(entidades) == 2
    for e in entidades:
        assert texto[e.inicio : e.fim] == e.valor


# --- lista vazia ---


def test_lista_vazia():
    assert adaptar_ocorrencias([], TipoDado.CPF) == []
