# NexService — Gerenciamento de Ordens de Serviço

## Integrantes

- Nicolas B. S. Liell
- Henrique B. de Souza
- Gabriela de Almeida Soares

## Sobre o projeto

Aplicação desktop desenvolvida em Python para o gerenciamento de ordens de serviço de uma assistência técnica.

O sistema permite:

- Cadastrar ordens de serviço com dados do cliente e do equipamento;
- Consultar ordens pelo nome do cliente ou número da OS;
- Listar todas as ordens cadastradas;
- Alterar a situação de uma ordem (Pendente, Em andamento, Concluído ou Entregue);
- Remover ordens mediante confirmação;
- Visualizar indicadores de quantidade de ordens e valores dos serviços.

## Tecnologias utilizadas

- Python 3
- Tkinter — interface gráfica
- ttk — componentes visuais, incluindo tabela e caixa de seleção

O projeto utiliza somente bibliotecas que fazem parte da biblioteca padrão do Python. Portanto, não há pacotes externos que precisem ser instalados pelo `pip`.

## Requisitos

- Python 3 instalado;
- Tkinter disponível na instalação do Python.

No Windows e no macOS, o Tkinter já acompanha a instalação padrão do Python. No Linux (Ubuntu/Debian), pode ser necessário instalá-lo separadamente:

```bash
sudo apt install python3-tk
```

Para verificar a versão do Python, execute no terminal:

```bash
python --version
```

No Windows, caso o comando acima não funcione, tente:

```bash
py --version
```

## Como executar

1. Baixe ou clone o repositório.
2. Abra o terminal na pasta do projeto.
3. (Opcional) Crie e ative um ambiente virtual, conforme a seção abaixo.
4. Execute o arquivo principal:

```bash
python nexService.py
```

> Se o arquivo principal tiver outro nome, substitua `main.py` pelo nome correto.

## Ambiente virtual (opcional)

O uso de ambiente virtual é opcional, já que o projeto não possui dependências externas.

Para criar e ativar no Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Para criar e ativar no Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Para desativar o ambiente virtual:

```bash
deactivate
```

A pasta `.venv` (que contém subpastas como `Include`, `Lib` e `Scripts`) é gerada automaticamente pelo Python e não faz parte do código-fonte. Por isso, ela não deve ser enviada ao repositório e está listada no `.gitignore`.

## Instalação das dependências

Não existem dependências externas neste projeto. O arquivo `requirements.txt` está incluído apenas para documentar essa informação.

Em projetos que utilizam dependências externas, a instalação normalmente é feita com:

```bash
pip install -r requirements.txt
```

Neste projeto, esse comando não instalará pacotes adicionais.

## Observação sobre os dados

As ordens de serviço são armazenadas temporariamente em uma lista na memória do programa. Assim, os registros são perdidos quando a aplicação é fechada. O código atual não utiliza banco de dados nem gravação em arquivos.

## Estrutura do projeto

```text
projeto/
├── .venv/            (ambiente virtual, não versionado)
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

O nome `main.py` é o arquivo que contém o código-fonte principal.

### Conteúdo sugerido para o `.gitignore`

```text
.venv/
__pycache__/
```

### Conteúdo sugerido para o `requirements.txt`

```text
# Sem dependências externas: o projeto usa apenas a biblioteca padrão do Python (Tkinter).
```