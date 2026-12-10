from enum import StrEnum


class TipoDado(StrEnum):
    CPF = "cpf"
    DATA = "data"
    CEP = "cep"
    NUMERO_TEL = "numero_tel"
    EMAIL = "email"


class TipoAcao(StrEnum):
    MASCARAR = "mascarar"
    PSEUDONIMIZAR = "pseudonimizar"
    ANONIMIZAR = "anonimizar"
    MANTER = "manter"
