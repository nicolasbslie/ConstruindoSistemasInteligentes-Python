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
- Alterar a situação de uma ordem;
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
3. Verifique se o arquivo principal do programa está nessa pasta.
4. Execute o comando correspondente ao nome do arquivo Python.

Se o arquivo principal estiver nomeado como `main.py`:

```bash
python main.py
```

No Windows, também pode ser utilizado:

```bash
py main.py
```

> Se o arquivo principal tiver outro nome, substitua `main.py` pelo nome correto.

## Instalação das dependências

Não existem dependências externas neste projeto. O arquivo `requirements.txt` está incluído para documentar essa informação.

Em projetos que utilizam dependências externas, a instalação normalmente é feita com:

```bash
pip install -r requirements.txt
```

Neste projeto, esse comando não instalará pacotes adicionais.

## Observação sobre os dados

As ordens de serviço são armazenadas temporariamente em uma lista na memória do programa. Assim, os registros são perdidos quando a aplicação é fechada. O código atual não utiliza banco de dados nem gravação em arquivos.

## Estrutura sugerida

```text
projeto/
├── main.py
├── README.md
└── requirements.txt
```

O nome `main.py` é uma sugestão para o arquivo que contém o código-fonte principal.
