<div align="center">

<img src="https://raw.githubusercontent.com/Escama-Code/jacarEV3/main/assets/logo.png" width="160" alt="Logo jacarEV3">

# jacarEV3 🐊

**Robótica educacional em Python. Em português. Sem complicação.**

Uma biblioteca para programar o LEGO MINDSTORMS EV3 com uma API em português,
projetada para aproximar estudantes e educadores da programação e da robótica.

[![PyPI](https://img.shields.io/pypi/v/jacarev3?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/project/jacarev3/)
[![Python](https://img.shields.io/pypi/pyversions/jacarev3?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/jacarev3/)
[![Downloads](https://img.shields.io/pypi/dm/jacarev3?style=flat-square)](https://pypi.org/project/jacarev3/)
[![MIT](https://img.shields.io/badge/licença-MIT-22c55e?style=flat-square)](https://github.com/Escama-Code/jacarEV3/blob/main/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/Escama-Code/jacarEV3?style=flat-square&logo=github)](https://github.com/Escama-Code/jacarEV3/stargazers)

[Documentação](https://i-barbosa.github.io/jacarEV3/) · [IDE online](https://escama-code.github.io/jacarEV3-IDE/public/) · [PyPI](https://pypi.org/project/jacarev3/) · [Reportar problema](https://github.com/Escama-Code/jacarEV3/issues)

</div>

---

## Visão geral

O **jacarEV3** implementa o protocolo Direct Commands do LEGO EV3 e oferece comandos em português para controlar motores, sensores, luzes e sons diretamente pelo computador. A instalação básica não possui dependências externas.

O projeto é voltado ao ensino de programação, robótica e pensamento computacional, tanto em aulas com equipamentos físicos quanto em atividades sem acesso imediato a um robô.

## Navegação

[Recursos](#recursos) · [Instalação](#instalação) · [Primeiros-passos](#primeiros-passos) · [IDE online](#ide-online) · [Documentação](#documentação) · [Desenvolvimento](#desenvolvimento) · [Colaboradores](#colaboradores)

## Recursos

| Recurso | O que você pode fazer |
| :--- | :--- |
| 🐍 API em português | Escrever código com comandos intuitivos, como `robo.apitar()` e `robo.led('VERDE')`. |
| ⚙️ Motores | Controlar velocidade, movimento contínuo, graus, voltas e encoder. |
| 🤖 Base motriz | Sincronizar dois motores para deslocamentos e curvas. |
| 📡 Sensores | Ler sensores e utilizar os modos disponíveis no protocolo EV3. |
| 🎮 Controle remoto | Utilizar teclado, gamepad (extra opcional) ou UDP. |
| 🧪 Diagnóstico | Testar motores e sensores, inclusive com apelidos e filtros de portas. |
| 💻 Sem robô físico | Executar comandos e testar lógica com `ConexaoFalsa`. |
| ♿ Acessibilidade | Utilizar recursos de anúncios e feedback para leitores de tela. |
| 📚 Robótica educacional | Explorar exemplos de seguir linha, desviar obstáculos e controlar o robô. |

## Instalação

**Requisitos:** Python 3.9 ou superior. Para Bluetooth, utilize um computador e um EV3 compatíveis com a conexão Bluetooth clássica.

```bash
python -m pip install jacarev3
```

Para atualizar uma instalação existente:

```bash
python -m pip install --upgrade jacarev3
```

No Windows, se `python` não for reconhecido, tente `py -m pip install jacarev3`.

<details>
<summary><strong>Dependências opcionais</strong></summary>

| Extra | Instalação |
| --- | --- |
| USB (HID) | `python -m pip install "jacarev3[usb]"` |
| Gamepad | `python -m pip install "jacarev3[pygame]"` |

</details>

## Primeiros passos

### 1. Conecte-se ao EV3 via Bluetooth

Pareie o EV3 nas configurações Bluetooth do computador e substitua o endereço MAC abaixo pelo endereço do seu equipamento.

```python
from jacarev3 import RoboEV3

with RoboEV3('00:16:53:64:F8:B8') as robo:
    robo.apitar()
    robo.led('VERDE')
    robo.testar_tudo()
```

### 2. Experimente sem um robô físico

```python
from jacarev3 import RoboEV3
from jacarev3.falso import ConexaoFalsa

with RoboEV3(conexao=ConexaoFalsa()) as robo:
    robo.apitar()
    robo.led('VERDE')
    robo.testar_tudo()
```

A conexão falsa permite executar código e configurar respostas de sensores sem hardware. Ela não simula física ou trajetórias.

### 3. Conecte-se por USB (experimental)

Instale primeiro o extra `jacarev3[usb]`.

```python
from jacarev3 import RoboEV3
from jacarev3.conexao import ConexaoUSB

with RoboEV3(conexao=ConexaoUSB()) as robo:
    robo.apitar()
    robo.led('VERDE')
```

> **Nota:** a documentação do projeto informa que a conexão USB ainda não foi validada em um EV3 físico. Relatos de testes em hardware são bem-vindos.

## IDE online

O ecossistema jacarEV3 também conta com uma IDE no navegador, com sandbox, campanha e simulação, para explorar a programação de forma interativa.

**[Acessar jacarEV3 IDE](https://escama-code.github.io/jacarEV3-IDE/public/)** · [Repositório da IDE](https://github.com/Escama-Code/jacarEV3-IDE)

## Documentação

| Guia | Conteúdo |
| --- | --- |
| [Introdução](https://github.com/Escama-Code/jacarEV3/blob/main/docs/basico.md) | Comandos básicos e primeiros experimentos. |
| [Base motriz](https://github.com/Escama-Code/jacarEV3/blob/main/docs/base-motriz.md) | Encoder, graus e movimentos sincronizados. |
| [Seguir linha](https://github.com/Escama-Code/jacarEV3/blob/main/docs/circuito.md) | Atividades com sensor de cor. |
| [Desviar obstáculos](https://github.com/Escama-Code/jacarEV3/blob/main/docs/desvio.md) | Lógica de reação a obstáculos. |
| [Controle remoto](https://github.com/Escama-Code/jacarEV3/blob/main/docs/controle.md) | Controle do robô por fontes de entrada. |
| [Sem robô físico](https://github.com/Escama-Code/jacarEV3/blob/main/docs/sem-robo.md) | Conexão falsa e testes. |
| [USB](https://github.com/Escama-Code/jacarEV3/blob/main/docs/usb.md) | Transporte alternativo via HID. |
| [Competição](https://github.com/Escama-Code/jacarEV3/blob/main/docs/competicao.md) | Aplicações em OBR e FLL. |
| [Planos de aula](https://github.com/Escama-Code/jacarEV3/tree/main/docs/aulas) | Materiais para educadores. |

## Estrutura do projeto

```text
jacarEV3/
├── assets/                 # Identidade visual
├── docs/                   # Guias e materiais educacionais
├── exemplos/               # Exemplos de código
├── src/jacarev3/           # Biblioteca Python
│   ├── robo.py             # API principal RoboEV3
│   ├── conexao.py          # Transportes Bluetooth e USB
│   ├── falso.py            # Conexão sem hardware
│   ├── protocolo.py        # Direct Commands
│   ├── fontes.py           # Fontes de controle remoto
│   ├── acessibilidade.py   # Recursos de acessibilidade
│   └── topicos/            # Receitas de robótica
├── tests/                  # Testes automatizados
└── pyproject.toml          # Configuração do pacote
```

## Desenvolvimento

```bash
git clone https://github.com/Escama-Code/jacarEV3.git
cd jacarEV3
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m mypy
```

Contribuições são bem-vindas! Consulte o [guia de contribuição](https://github.com/Escama-Code/jacarEV3/blob/main/CONTRIBUTING.md), o [histórico de alterações](https://github.com/Escama-Code/jacarEV3/blob/main/CHANGELOG.md) e a [política de segurança](https://github.com/Escama-Code/jacarEV3/blob/main/SECURITY.md).

## Colaboradores

<div align="center">
<a href="https://github.com/Escama-Code/jacarEV3/graphs/contributors">
<img src="https://contrib.rocks/image?repo=Escama-Code/jacarEV3" alt="Colaboradores do jacarEV3">
</a>
</div>

| Colaborador | Principais contribuições |
| --- | --- |
| [Ítalo Vinicius](https://github.com/i-barbosa) | Mantenedor — protocolo, RoboEV3, erros e documentação. |
| [Miguel Arcanjo](https://github.com/MiguelAR098) | Encoder, motor por graus, base motriz e controle remoto. |
| [Adrews](https://github.com/Adrews1) | Parâmetro `portas=`, apelidos e filtros nos métodos de diagnóstico. |

Os créditos são um resumo editorial; o [histórico de contribuições](https://github.com/Escama-Code/jacarEV3/graphs/contributors) registra a evolução do projeto.

## Licença

Distribuído sob a licença [MIT](https://github.com/Escama-Code/jacarEV3/blob/main/LICENSE).

---

<div align="center">
<img src="https://raw.githubusercontent.com/Escama-Code/jacarEV3/main/assets/escama-logo.png" width="80" alt="Escama Code">

Desenvolvido no ecossistema **[Escama Code](https://github.com/Escama-Code)** · Programa Embarque Digital

**Código aberto para transformar a aprendizagem em movimento.**

</div>
