# VINIK to Xbox 360 Controller

Projeto em Python que converte os comandos de um controle USB VINIK Play 2 em um controle virtual de Xbox 360 no Windows.

A aplicação lê os botões e eixos do controle físico e envia os comandos para um controle virtual, permitindo utilizar o VINIK em jogos e programas compatíveis com XInput.

## Requisitos

- Windows 10 ou 11
- Python 3.11 ou superior
- Controle VINIK Play 2 conectado via USB
- [ViGEmBus](https://github.com/nefarius/ViGEmBus/releases)

## Instalação

Acesse a página de releases do [ViGEmBus](https://github.com/nefarius/ViGEmBus/releases).
Baixe o instalador mais recente (ViGEmBus_Setup.exe).
Execute o instalador e siga as instruções.
Ao finalizar, reinicie o computador caso seja solicitado.

Clone o repositório:

```bash
git clone https://github.com/lucaasleal/vinik-to-xbox.git
cd vinik-to-xbox
```

Crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install pygame vgamepad
```

Instale o ViGEmBus para habilitar a criação do controle virtual.

## Como executar

Conecte o controle VINIK ao computador e execute:

```bash
python main.py
```

O programa criará um controle virtual de Xbox 360 e transmitirá os comandos do controle físico.

Para encerrar, pressione `Ctrl + C` no terminal.

## Mapeamento dos comandos

| Controle VINIK | Controle Xbox 360 |
|---|---|
| Triângulo | Y |
| Círculo | B |
| X (cruz) | A |
| Quadrado | X |
| L1 | LB |
| R1 | RB |
| L2 | LT |
| R2 | RT |
| Select | Back |
| Start | Start |
| Analógicos | Analógicos |
| Direcional | D-Pad |

## Tecnologias

- Python
- Pygame
- vgamepad
- ViGEmBus
- XInput

## Observações

O controle virtual depende do ViGEmBus instalado no Windows. O controle físico deve estar conectado antes de iniciar o programa.
