from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType

from nucleo.enums import TipoAcao


@dataclass(frozen=True)
class Decisoes:
    # Escolhas individuais: id da entidade -> ação.
    # Mapping = "algo que se lê como dicionário" (o campo vira somente leitura)
    por_id: Mapping[str, TipoAcao] = field(default_factory=dict)

    # Uma ação que vale para todas as ocorrências, ou None se o usuário não escolheu
    para_todas: TipoAcao | None = None

    def __post_init__(self) -> None:
        # Roda uma vez, logo depois de o objeto ser criado.

        # 1) Cópia: isola o objeto do dicionário original que veio de fora
        copia = dict(self.por_id)

        # 2) Proxy: visão somente leitura, ler funciona e escrever dá TypeError
        protege_copia = MappingProxyType(copia)

        # 3) O frozen proíbe self.por_id = ..., então usamos object.__setattr__
        object.__setattr__(self, "por_id", protege_copia)


def decidir(id_entidade: str, decisoes: Decisoes) -> TipoAcao:
    # Fila de precedência: o mais específico vem primeiro.
    # 1º: o usuário escolheu algo para esta ocorrência
    if id_entidade in decisoes.por_id:
        return decisoes.por_id[id_entidade]

    # 2º: o usuário escolheu uma ação para todas
    if decisoes.para_todas is not None:
        return decisoes.para_todas

    # 3º: nenhuma escolha. Padrão seguro: nunca expor sem o usuário pedir.
    # MANTER só sai se foi escolhido explicitamente.
    return TipoAcao.MASCARAR
