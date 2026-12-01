from dataclasses import asdict, dataclass

from anonimizador.nucleo.tipo_dados import TipoDado


# Imutável para evitar alterações acidentais após a validação dos índices
@dataclass(frozen=True)
class Entidade:
    id: str
    tipo: TipoDado
    valor: str
    inicio: int
    fim: int
    origem: str | None = None
    contexto: str | None = None
    confianca: float | None = None

    def __post_init__(self) -> None:
        # Garante que o intervalo não é negativo nem vazio e que a distância
        # entre início e fim corresponde exatamente à quantidade de caracteres de valor

        inicio, fim, valor = self.inicio, self.fim, self.valor
        valido = 0 <= inicio < fim and fim - inicio == len(valor)

        if not valido:
            raise ValueError(
                f"Índices inválidos ({inicio}:{fim}) para o tamanho de"
                f" '{valor}' ({len(valor)})."
            )

    def para_dict(self) -> dict:
        # Retorna uma cópia profunda dos atributos da instância como dicionário.
        # Inclui campos opcionais mesmo quando o valor for None.

        return asdict(self)
