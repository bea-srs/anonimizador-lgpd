# Anonimizador LGPD

![CI](https://github.com/bea-srs/anonimizador-lgpd/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Projeto de estudo em Python que encontra dados pessoais em textos, para que possam ser mascarados antes de o texto ser guardado, compartilhado ou enviado a um modelo de linguagem. A referência é a Lei Geral de Proteção de Dados (Lei nº 13.709/2018), e o projeto é a base de um futuro agente de proteção de dados.

**ATENÇÃO:** ESTE README COBRE APENAS INFORMAÇÕES DA FASE 1. AO TÉRMINO DA FASE 2 SERÁ ATUALIZADO.

Status: a Fase 1 (detectores) está concluída e a Fase 2 (transformação dos dados) está em andamento. As Fases 3 e 4 ainda estão em planejamento.

## Fases do projeto

**Fase 1: detectores (concluída).** Detectores de CPF, e-mail, telefone, CEP e data, com expressões regulares, validação das regras de cada dado, posição exata de cada ocorrência e testes unitários.

**Fase 2: transformação (em andamento).** Mascaramento, pseudonimização e anonimização do texto a partir das ocorrências encontradas, avaliadas com um teste de integração em um arquivo `.txt`.

**Fase 3: pipeline (planejada).** Junta leitura, detecção e transformação em um fluxo só, aceitando arquivos `.txt`, `.csv`, `.json` e `.pdf`. Inclui um relatório com a contagem por tipo de dado, sem expor o dado original, e um benchmark (gabarito, precisão e recall) para medir a qualidade da detecção.

**Fase 4: agente de IA local (planejada).** Um modelo local que só detecta: ajuda a pegar com mais precisão o que os detectores da Fase 1 já cobrem e inclui o que regex não alcança, como nomes completos e endereços (logradouro, número, bairro, cidade, estado e país). A transformação continua nos módulos da Fase 2.

## Princípios

- Nenhum dado pessoal deve seguir adiante sem passar pela anonimização. Na dúvida entre falso positivo e falso negativo, vale o falso positivo, sempre dentro das regras de cada detector (o CPF precisa fechar nos dígitos verificadores, o telefone precisa ter DDD válido).
- Tudo roda localmente, sem API e sem enviar texto a serviços externos. Se entrar IA generativa, será um modelo local.
- O pacote não depende de bibliotecas externas. pytest, Faker e ruff são usados só no desenvolvimento.
- Os detectores são funções simples, testadas e independentes de qualquer framework de IA.

## Detectores

| Detector | Estado | O que reconhece |
|---|---|---|
| CPF | Pronto | Com ou sem pontuação, com validação dos dígitos verificadores |
| E-mail | Pronto | Formatos comuns, sem implementar a RFC completa |
| Telefone | Pronto | Formatos brasileiros, com DDI opcional e validação de DDD |
| CEP | Pronto | Formato `00000-000`, ou 8 dígitos depois de `cep`, `zip`, `zip code` ou `código postal` |
| Data | Pronto | `DD/MM/AAAA`, `DD.MM.AA`, `DD-MM-AAAA`, `AAAA-MM-DD` e `AAAA/MM/DD`, só datas que existem no calendário, não futuras e com no máximo 120 anos |

Todos devolvem uma lista de `(valor, início, fim)`. A posição vem do objeto `re.Match`, o que permite mascarar o trecho exato no texto original.

## Uso

```python
from anonimizador.detectores.detector_cpf import detectar_cpfs
from anonimizador.detectores.detector_email import detectar_emails

texto = "CPF 529.982.247-25, e-mail ana@exemplo.com"

detectar_cpfs(texto)  # [('529.982.247-25', 4, 18)]
detectar_emails(texto)  # [('ana@exemplo.com', 27, 42)]
```

Para ler um dos arquivos de exemplo:

```python
from anonimizador.entrada.leitor import ler_texto
from anonimizador.detectores.detector_cpf import detectar_cpfs

texto = ler_texto("data/exemplos/texto_exemplo.txt")
detectar_cpfs(texto)
```

O leitor aceita `.txt`, `.csv`, `.json` e `.pdf` (o PDF precisa do `pypdf`, instalado à parte). Por enquanto o CSV é lido como texto corrido.

## Arquitetura

O fluxo abaixo é o planejado. Os detectores e o leitor já existem; a transformação está em andamento (Fase 2) e o pipeline e o agente vêm depois.

```mermaid
flowchart LR
    A[Texto de entrada] --> B["Detectores<br/>CPF · E-mail · Telefone · CEP · Data"]
    B --> C[Entidades detectadas]
    C --> D["Transformação<br/>mascaramento / pseudonimização"]
    C --> E[Relatório de dados encontrados]
    D --> F[Texto transformado]
    F --> G["Agente de IA (local)"]
```

Cada etapa é independente. A detecção não conhece o agente, então ele pode ser trocado sem mexer nos detectores.

## Estrutura do projeto

```
anonimizador-lgpd/
├── .github/
│   ├── workflows/
│   │   └── ci.yml
│   └── dependabot.yml
├── data/
│   └── exemplos/
│       ├── clientes_exemplo.csv
│       └── texto_exemplo.txt
├── scripts/
│   └── gerar_dados.py
├── src/
│   └── anonimizador/
│       ├── detectores/
│       │   ├── detector_cep.py
│       │   ├── detector_cpf.py
│       │   ├── detector_data.py
│       │   ├── detector_email.py
│       │   └── detector_numero_tel.py
│       ├── entrada/
│       │   └── leitor.py
│       └── nucleo/
│           ├── deteccao.py
│           └── utils.py
├── tests/
│   └── unitarios/
│       └── detectores/
│           ├── test_detector_cep.py
│           ├── test_detector_cpf.py
│           ├── test_detector_data.py
│           ├── test_detector_email.py
│           └── test_detector_numero_tel.py
├── .gitignore
├── .pre-commit-config.yaml
├── LICENSE
├── pyproject.toml
├── README.md
└── SECURITY.md
```

## Instalação e testes

Requer Python 3.12 ou superior.

```bash
git clone https://github.com/bea-srs/anonimizador-lgpd.git
cd anonimizador-lgpd
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

Os testes cobrem casos válidos, inválidos e de borda: CPF com dígitos repetidos ou verificadores errados, datas que não existem, números com dígitos a mais e dados colados em prefixos e sufixos. Os e-mails de teste usam o domínio reservado `example.com`. O CI roda os mesmos testes a cada push e pull request.

## Limitações

Os detectores usam expressões regulares e regras de validação, então erros de detecção são possíveis.

- Dados escritos fora dos formatos esperados podem passar despercebidos.
- Cada detector segue as regras do próprio dado. O que não passa nelas não é tratado como esse dado.
- Telefone: só formatos brasileiros, e números sem DDD são rejeitados.
- E-mail: cobre os casos comuns, sem a especificação completa (RFC).
- CEP: oito dígitos soltos, sem hífen e sem palavra-chave antes, não são detectados.
- Data: o detector reconhece qualquer data válida nos formatos aceitos, não só datas de nascimento. É uma escolha pelo falso positivo.
- CSV é lido como texto corrido; ainda não há tratamento por coluna.
- Nomes, endereços por extenso e outros identificadores em texto livre ainda não são detectados.
- O projeto trata dados pessoais comuns. Dados pessoais sensíveis (art. 5º, II, como saúde e biometria) não são detectados.
- É um projeto de estudo e não garante conformidade legal. Para uso em produção, é preciso revisão jurídica e de segurança.

## Anonimização, pseudonimização e mascaramento

Na LGPD esses termos têm efeitos diferentes:

| Técnica | O que faz | Efeito na LGPD |
|---|---|---|
| Mascaramento | Oculta parte do dado (`***.982.247-**`) | Reduz a exposição, mas o dado continua pessoal |
| Pseudonimização | Troca o dado por um identificador (`[CPF_1]`) e guarda a correspondência separada | É reversível e continua sendo dado pessoal (art. 13, §4º) |
| Anonimização | Impede a reidentificação por meios razoáveis | É irreversível e o dado deixa de ser pessoal (art. 12) |

Cada técnica será um módulo separado, para quem usa escolher qual aplicar. Antes de chamar qualquer resultado de "anonimizado", o projeto vai avaliar o risco de reidentificação.

## Privacidade e segurança

- Os arquivos de `data/` são sintéticos, gerados com [Faker](https://faker.readthedocs.io/). Os números podem coincidir por acaso com documentos reais, então não use fora dos testes.
- Nunca versione dados pessoais reais neste repositório.
- Para reportar uma falha, veja o [SECURITY.md](SECURITY.md).

## Tecnologias

Python, pytest, Faker, ruff, pre-commit e GitHub Actions.

## Licença

Beatriz ([@bea-srs](https://github.com/bea-srs)). Distribuído sob a licença MIT; veja o arquivo [LICENSE](LICENSE).
