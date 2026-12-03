"""
RESUMO COMENTADO — Tópico 03: PySide6 e Qt Designer
====================================================

Fluxo de trabalho da aula:
    Criar a interface no Qt Designer -> salvar o .ui -> converter para Python
    -> conectar os eventos -> executar a aplicação.

--------------------------------------------------------------------------
1. PREPARANDO O AMBIENTE (comandos de terminal, não são código Python)
--------------------------------------------------------------------------
    py -m venv .venv                      # cria o ambiente virtual
    source .venv/Scripts/activate         # ativa (Git Bash)
    .\\.venv\\Scripts\\Activate.ps1          # ativa (PowerShell)
    python -m pip install PySide6         # instala o PySide6

Ferramentas que vêm com o PySide6:
    pyside6-designer   -> constrói interfaces visualmente
    pyside6-uic        -> converte arquivos .ui em Python
    pyside6-rcc        -> gerencia recursos (imagens, ícones)

--------------------------------------------------------------------------
2. INTEGRANDO O QT DESIGNER COM PYTHON (comandos de terminal)
--------------------------------------------------------------------------
    pyside6-designer                                 # abre o Designer
    # No Designer: Main Window > Create; salve como principal.ui (Ctrl+S)
    # Ctrl+R mostra uma pré-visualização da interface.
    pyside6-uic principal.ui -o ui_principal.py      # converte .ui -> .py

Estrutura do projeto:
    aula_pyside6/
        .venv/
        principal.ui        <- interface (XML), feita no Designer
        ui_principal.py     <- gerado pelo uic (NÃO editar à mão!)
        main.py             <- lógica da aplicação

Com o Designer, o main.py ficaria assim:

    from PySide6.QtWidgets import QApplication, QMainWindow
    from ui_principal import Ui_MainWindow

    app = QApplication([])
    janela = QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(janela)       # adiciona os componentes à janela
    ui.btnConfirmar.clicked.connect(cumprimentar)
    janela.show()
    app.exec()

Para que ESTE arquivo rode sozinho (sem precisar do Designer), a interface
é montada por código na classe Ui_MainWindow abaixo, imitando o que o
pyside6-uic geraria: os mesmos objectNames (txtNome, btnConfirmar...) e o
mesmo método setupUi().
"""

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)
from PySide6.QtCore import Qt


# ==========================================================================
# 3. INTERFACE (no curso, este trecho seria o ui_principal.py gerado)
# ==========================================================================
class Ui_MainWindow:
    """Imita a classe gerada pelo pyside6-uic."""

    def setupUi(self, MainWindow):
        # windowTitle: título da janela
        MainWindow.setWindowTitle("Sistema de boas-vindas")
        MainWindow.resize(400, 250)

        # centralwidget: área central da Main Window
        self.centralwidget = QWidget(MainWindow)
        MainWindow.setCentralWidget(self.centralwidget)

        # ----------------------------------------------------------------
        # Componentes principais (Widget Box do Designer)
        # Prefixos de nome sugeridos: lbl, txt, btn, cmb, chk, spn, lst
        # O objectName é o nome usado no código Python (ui.txtNome ...)
        # ----------------------------------------------------------------
        # QLabel -> apresenta textos (Label no Tkinter)
        self.lblTitulo = QLabel("Digite seu nome:")
        self.lblTitulo.setObjectName("lblTitulo")

        # QLineEdit -> texto de uma linha (Entry no Tkinter)
        self.txtNome = QLineEdit()
        self.txtNome.setObjectName("txtNome")
        # placeholderText: texto de orientação dentro do campo
        self.txtNome.setPlaceholderText("Ex.: Aragorn")

        # QPushButton -> executa ações (Button no Tkinter)
        self.btnConfirmar = QPushButton("Confirmar")
        self.btnConfirmar.setObjectName("btnConfirmar")

        self.btnLimpar = QPushButton("Limpar")
        self.btnLimpar.setObjectName("btnLimpar")

        # alignment: alinhamento do conteúdo do Label
        self.lblResultado = QLabel("Resultado")
        self.lblResultado.setObjectName("lblResultado")
        self.lblResultado.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # ----------------------------------------------------------------
        # LAYOUTS: organizam os componentes automaticamente e permitem
        # que se adaptem ao redimensionamento da janela.
        #   QVBoxLayout -> de cima para baixo   (Vertical Layout)
        #   QHBoxLayout -> lado a lado          (Horizontal Layout)
        #   QGridLayout -> linhas e colunas     (Grid Layout)
        #   QFormLayout -> rótulos e campos     (Form Layout)
        # ----------------------------------------------------------------
        linha_botoes = QHBoxLayout()
        linha_botoes.addWidget(self.btnConfirmar)
        linha_botoes.addWidget(self.btnLimpar)

        layout = QVBoxLayout(self.centralwidget)
        layout.addWidget(self.lblTitulo)
        layout.addWidget(self.txtNome)
        layout.addLayout(linha_botoes)
        layout.addWidget(self.lblResultado)


# ==========================================================================
# 4. LÓGICA DA APLICAÇÃO (no curso, este trecho ficaria no main.py)
# ==========================================================================

# --- SLOT: função executada quando o sinal for emitido --------------------
def cumprimentar():
    # 4.1 Capturar informações: text() (equivale ao get() do Tkinter)
    # strip() remove espaços no início e no fim
    nome = ui.txtNome.text().strip()

    # Validação simples: campo vazio -> mensagem de erro
    if nome == "":
        # 4.2 Alterar informações: setText() (equivale ao config(text=...))
        ui.lblResultado.setText("Informe seu nome!")
    else:
        ui.lblResultado.setText(f"Olá, {nome}!")


def limpar():
    # 4.3 Limpar um campo: clear() (equivale ao delete(0, END))
    ui.txtNome.clear()
    ui.lblResultado.setText("Resultado")


def ao_digitar(texto):
    # 4.4 Habilitar/desabilitar componentes: setEnabled(True/False)
    # (equivale ao config(state="disabled") do Tkinter)
    # Aqui o botão só fica ativo quando há algo digitado.
    ui.btnConfirmar.setEnabled(texto.strip() != "")


# --- Inicialização (sempre nesta ordem) ----------------------------------
app = QApplication([])              # inicializa a aplicação gráfica
janela = QMainWindow()              # cria a janela principal
ui = Ui_MainWindow()                # instancia a interface
ui.setupUi(janela)                  # adiciona os componentes à janela

# ==========================================================================
# 5. SIGNALS AND SLOTS (programação orientada a eventos)
#    Signal: indica que algo aconteceu (ex.: um clique)
#    Slot:   função executada quando o sinal é emitido
#
# Regras:
#   - passe a função SEM parênteses (connect(cumprimentar), não cumprimentar())
#   - conecte DEPOIS de setupUi() e ANTES de app.exec()
#
# Principais sinais:
#   clicked             -> botão clicado
#   textChanged         -> conteúdo de um campo alterado
#   returnPressed       -> Enter pressionado em um QLineEdit
#   currentIndexChanged -> opção mudou em um QComboBox
#   valueChanged        -> valor numérico mudou (QSpinBox)
# ==========================================================================
ui.btnConfirmar.clicked.connect(cumprimentar)
ui.btnLimpar.clicked.connect(limpar)
ui.txtNome.returnPressed.connect(cumprimentar)   # Enter também confirma
ui.txtNome.textChanged.connect(ao_digitar)

# Estado inicial: botão desabilitado até o usuário digitar algo
ui.btnConfirmar.setEnabled(False)

janela.show()                       # exibe a janela

# app.exec() mantém a aplicação rodando e processando eventos
# (função parecida com o mainloop() do Tkinter)
app.exec()


# ==========================================================================
# 6. COMPARATIVO TKINTER x PYSIDE6
# --------------------------------------------------------------------------
#   Finalidade           Tkinter                  PySide6
#   Capturar texto       get()                    text()
#   Alterar texto        config(text=...)         setText()
#   Limpar campo         delete(0, END)           clear()
#   Desabilitar botão    config(state="disabled") setEnabled(False)
#   Processar eventos    mainloop()               exec()
#   Evento do botão      command=funcao           clicked.connect(funcao)
#   Organização          pack(), grid(), place()  Vertical/Horizontal/Grid/Form Layout
#
# 7. ALTERANDO UMA INTERFACE EXISTENTE
#   Abra o principal.ui no Designer, altere, salve e converta de novo:
#       pyside6-uic principal.ui -o ui_principal.py
#       python main.py
#   Se um objectName mudar ou for removido, ajuste também o main.py.
# ==========================================================================