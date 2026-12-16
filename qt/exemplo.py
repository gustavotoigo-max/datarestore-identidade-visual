"""Janela de exemplo do tema Datarestore. Rode: python exemplo.py  (ou: python exemplo.py escuro)"""

import sys
from pathlib import Path

from PyQt5 import QtCore, QtGui, QtSvg, QtWidgets

from datarestore_tema import Cartao, FaixaDestaque, JanelaSemBorda, aplicar_tema

KIT = Path(__file__).resolve().parent.parent
# no kit: logos/svg; no repositório do site: src/assets/brand
PASTA_LOGOS = next((p for p in (KIT / "logos" / "svg", KIT.parents[1] / "src" / "assets" / "brand") if p.is_dir()), KIT)
ICONE = next((p for p in (KIT / "icones-app" / "datarestore.ico", PASTA_LOGOS / "favicon.ico") if p.is_file()), None)


def logo(nome: str, largura: int) -> QtWidgets.QLabel:
    """Desenha o logo SVG nítido em qualquer tamanho/escala de tela."""
    r = QtSvg.QSvgRenderer(str(PASTA_LOGOS / nome))
    tam = r.defaultSize().scaled(largura, 10_000, QtCore.Qt.KeepAspectRatio)
    escala = QtWidgets.QApplication.instance().devicePixelRatio()
    img = QtGui.QPixmap(tam * escala)
    img.setDevicePixelRatio(escala)
    img.fill(QtCore.Qt.transparent)
    p = QtGui.QPainter(img)
    r.render(p, QtCore.QRectF(0, 0, tam.width(), tam.height()))
    p.end()
    lbl = QtWidgets.QLabel()
    lbl.setPixmap(img)
    return lbl


def montar(escuro: bool = False) -> QtWidgets.QWidget:
    app = QtWidgets.QApplication.instance()
    c = aplicar_tema(app, escuro)
    # janela "borda infinita": sem a barra do Windows; o cabeçalho escuro vai até a borda
    janela = JanelaSemBorda(cores=c, titulo="Datarestore — exemplo de tema")
    if ICONE:
        janela.setWindowIcon(QtGui.QIcon(str(ICONE)))
    janela.resize(980, 660)
    janela.barra.area.addWidget(logo("logo-horizontal-negativo.svg", 220))
    janela.barra.area.addStretch()
    janela.barra.area.addWidget(QtWidgets.QLabel("Gerador de Listagem"))
    raiz = janela.corpo

    corpo = QtWidgets.QVBoxLayout()
    corpo.setContentsMargins(32, 28, 32, 32)
    corpo.setSpacing(20)
    raiz.addLayout(corpo)

    corpo.addWidget(QtWidgets.QLabel("■ NOVA LISTAGEM", objectName="sobretitulo"))
    corpo.addWidget(QtWidgets.QLabel("Publicar resultado da recuperação", objectName="titulo"))

    linha = QtWidgets.QHBoxLayout()
    linha.setSpacing(20)
    corpo.addLayout(linha)

    cartao = Cartao(cores=c)
    lf = QtWidgets.QVBoxLayout(cartao)
    lf.setContentsMargins(26, 24, 26, 24)
    lf.setSpacing(10)
    lf.addWidget(QtWidgets.QLabel("Dados da OS", objectName="subtitulo"))
    lf.addWidget(QtWidgets.QLabel("Informe o número da OS e a pasta recuperada.", objectName="apoio"))
    lf.addWidget(QtWidgets.QLineEdit(placeholderText="Número da OS (ex.: DR90943)"))
    lf.addWidget(QtWidgets.QLineEdit(placeholderText="Pasta com os arquivos"))
    barra = QtWidgets.QProgressBar(value=62, textVisible=False)
    barra.setFixedHeight(8)
    lf.addWidget(barra)
    bts = QtWidgets.QHBoxLayout()
    bts.addWidget(QtWidgets.QPushButton("Cancelar"))
    bts.addStretch()
    bts.addWidget(QtWidgets.QPushButton("Publicar no site  →", objectName="primario"))
    lf.addLayout(bts)
    linha.addWidget(cartao, 3)

    resumo = Cartao(cores=c)
    lr = QtWidgets.QVBoxLayout(resumo)
    lr.setContentsMargins(26, 24, 26, 24)
    lr.addWidget(QtWidgets.QLabel("ARQUIVOS", objectName="sobretitulo"))
    lr.addWidget(QtWidgets.QLabel("12.480", objectName="numero"))
    lr.addWidget(QtWidgets.QLabel("recuperados nesta OS", objectName="apoio"))
    lr.addStretch()
    linha.addWidget(resumo, 2)

    faixa = FaixaDestaque(cores=c)
    faixa.setMinimumHeight(120)
    lx = QtWidgets.QHBoxLayout(faixa)
    lx.setContentsMargins(32, 22, 32, 22)
    txt = QtWidgets.QLabel("<b style='font-family:Montserrat;font-size:15pt'>DATA<span style='color:#BFE0FF'>RESTORE</span> "
                           "RECUPERADORA DE DADOS</b><br>Faixa de destaque com grade que some aos poucos.")
    txt.setStyleSheet("color:#FFFFFF; background:transparent")
    lx.addWidget(txt)
    lx.addStretch()
    lx.addWidget(QtWidgets.QPushButton("Plantão 24h", objectName="plantao"))
    corpo.addWidget(faixa)
    return janela


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    j = montar(escuro="escuro" in sys.argv[1:])
    j.show()
    sys.exit(app.exec_())
