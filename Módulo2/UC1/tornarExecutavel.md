# Como transformar o projeto Python em executável (.exe)

Siga os passos abaixo para transformar o projeto Python em um arquivo executável, permitindo abrir o sistema sem precisar executar o código manualmente pelo terminal.

## 1. Entrar na pasta do projeto

Primeiramente, abra o terminal e acesse a pasta onde está localizado o projeto.

Exemplo:

```bash
cd Módulo2/UC1/SGAT
```

## 2. Ativar o ambiente virtual

Ative o ambiente virtual (`venv`) do projeto para utilizar as dependências instaladas nele.

```bash
source .venv/Scripts/Activate
```

Após executar o comando, verifique se o ambiente virtual foi ativado corretamente. Geralmente, o nome `.venv` aparecerá no início da linha do terminal.

## 3. Instalar o PyInstaller

Com o ambiente virtual ativado, instale o PyInstaller, ferramenta responsável por transformar arquivos Python em executáveis.

```bash
pip install pyinstaller
```

## 4. Gerar o executável

Agora, execute o comando abaixo para gerar o arquivo executável:

```bash
pyinstaller --onefile --windowed nexService.py
```

**Entendendo o comando:**

- `pyinstaller`: executa a ferramenta PyInstaller.
- `--onefile`: reúne os arquivos necessários em um único executável.
- `--windowed`: executa o programa sem abrir uma janela de terminal junto com a aplicação.
- `nexService.py`: nome do arquivo Python principal do projeto.

**Observação:** Caso seu arquivo principal tenha outro nome, substitua `nexService.py` pelo nome correto.

## 5. Localizar o executável

Após a conclusão do processo, o PyInstaller criará algumas pastas e arquivos no projeto.

O executável estará localizado dentro da pasta:

```text
dist/
```

Exemplo da estrutura gerada:

```text
SGAT/
├── .venv/
├── build/
├── dist/
│   └── nexService.exe
├── nexService.spec
└── nexService.py
```

## 6. Executar o sistema

Entre na pasta `dist` e execute o arquivo `nexService.exe`.

Pronto! O sistema agora pode ser iniciado diretamente pelo executável, sem precisar abrir o código Python pelo terminal.

---

**Importante:** O processo de geração deve ser realizado no sistema operacional em que o executável será utilizado. Para Windows, o PyInstaller gera arquivos `.exe`.