"""Tema visual Datarestore para programas PyQt5 (Windows).

Uso mínimo:

    from datarestore_tema import aplicar_tema, Cartao, FaixaDestaque
    app = QtWidgets.QApplication(sys.argv)
    aplicar_tema(app)              # fontes + cores + estilo dos controles
    cartao = Cartao()              # "janela" branca com borda fina, cantos arredondados e sombra

Copie a pasta `fontes/` do kit para junto deste arquivo (ou ajuste PASTAS_FONTES).
Tudo aqui reproduz o CSS do site (src/assets/css/main.css).
"""

from __future__ import annotations

from pathlib import Path

from PyQt5 import QtCore, QtGui, QtWidgets

# ------------------------------------------------------------------ cores (iguais ao site)
CORES = {
    "azul_confianca": "#03235C",  # títulos, "DATA" do logo, cartões escuros
    "azul_tecnologia": "#0662E6",  # botões principais, links, "RESTORE"
    "azul_tecnologia_hover": "#0550C4",
    "azul_escudo": "#0A88F3",
    "azul_claro": "#00AEF6",  # detalhes técnicos, cantos de mira, foco
    "noite": "#041A40",  # cabeçalhos/faixas escuras
    "fundo_claro": "#E8F4FF",
    "fundo_secao": "#F3F8FF",
    "superficie": "#FFFFFF",
    "titulo": "#03235C",
    "texto": "#14223D",
    "texto_apoio": "#4A5875",
    "cinza": "#5B6780",
    "borda": "#DCE6F5",
    "borda_forte": "#C9D6EA",
    "faixa_ini": "#03235C",  # degradê das faixas de destaque
    "faixa_fim": "#0662E6",
    "ambar": "#FFB020",  # só plantão 24h / avisos
    "verde_whatsapp": "#10844A",
    "erro": "#D92D20",
}

CORES_ESCURO = {
    **CORES,
    "azul_confianca": "#1A2230",
    "azul_tecnologia": "#3B7BDA",
    "azul_tecnologia_hover": "#3369BC",
    "azul_claro": "#62BCE0",
    "noite": "#0B0F15",
    "fundo_claro": "#1F2834",
    "fundo_secao": "#131922",
    "superficie": "#161C25",
    "titulo": "#EBEFF4",
    "texto": "#D3DAE4",
    "texto_apoio": "#98A3B3",
    "cinza": "#8692A4",
    "borda": "#252F3D",
    "borda_forte": "#323D4E",
    "ambar": "#E6A63A",
    "faixa_ini": "#18212E",
    "faixa_fim": "#24395A",
}

FONTE_TITULO = "Montserrat"
FONTE_TEXTO = "IBM Plex Sans"
FONTE_NUMEROS = "IBM Plex Mono"

_AQUI = Path(__file__).resolve().parent
# procura "fontes/" ao lado deste arquivo e, no kit, uma pasta acima
PASTAS_FONTES = (_AQUI / "fontes", _AQUI.parent / "fontes")


def carregar_fontes(pastas=PASTAS_FONTES) -> None:
    """Registra as fontes TTF do kit (não precisa instalar no Windows)."""
    for pasta in pastas:
        for arquivo in sorted(Path(pasta).glob("*.ttf")):
            QtGui.QFontDatabase.addApplicationFont(str(arquivo))


def folha_de_estilo(c: dict = CORES) -> str:
    """QSS equivalente aos botões, campos e textos do site."""
    return f"""
    QWidget {{ font-family: "{FONTE_TEXTO}", "Segoe UI"; font-size: 10.5pt; color: {c['texto']}; }}
    QMainWindow, #fundo {{ background: {c['fundo_secao']}; }}

    /* títulos */
    #titulo {{ font-family: "{FONTE_TITULO}"; font-weight: 800; font-size: 20pt; color: {c['titulo']}; }}
    #subtitulo {{ font-family: "{FONTE_TITULO}"; font-weight: 700; font-size: 13pt; color: {c['titulo']}; }}
    #sobretitulo {{ font-family: "{FONTE_NUMEROS}"; font-weight: 600; font-size: 8.5pt; letter-spacing: 2px; color: {c['azul_tecnologia']}; }}
    #apoio {{ color: {c['texto_apoio']}; }}
    #numero {{ font-family: "{FONTE_NUMEROS}"; font-weight: 600; font-size: 22pt; color: {c['azul_tecnologia']}; }}

    /* cabeçalho escuro */
    #cabecalho {{ background: {c['noite']}; }}
    #cabecalho QLabel {{ color: #FFFFFF; }}

    /* botões (site: raio 12px, altura 50px, peso 600) */
    QPushButton {{
        min-height: 40px; padding: 0 20px; border-radius: 12px; font-weight: 600;
        background: {c['superficie']}; color: {c['titulo']};
        border: 1.5px solid {c['borda_forte']};
    }}
    QPushButton:hover {{ border-color: {c['azul_tecnologia']}; color: {c['azul_tecnologia']}; }}
    QPushButton#primario {{ background: {c['azul_tecnologia']}; color: #FFFFFF; border-color: {c['azul_tecnologia']}; }}
    QPushButton#primario:hover {{ background: {c['azul_tecnologia_hover']}; border-color: {c['azul_tecnologia_hover']}; }}
    QPushButton#primario:disabled {{ background: #9EB7EC; border-color: #9EB7EC; }}
    QPushButton#plantao {{ background: {c['ambar']}; color: #2E1D00; border-color: {c['ambar']}; font-weight: 700; }}

    /* campos (site: raio 12px, borda 1.5px, foco azul + anel claro) */
    QLineEdit, QComboBox, QSpinBox, QPlainTextEdit, QTextEdit {{
        background: {c['superficie']}; border: 1.5px solid {c['borda_forte']}; border-radius: 12px;
        padding: 8px 12px; selection-background-color: {c['azul_tecnologia']};
    }}
    QLineEdit:focus, QComboBox:focus, QPlainTextEdit:focus, QTextEdit:focus {{ border-color: {c['azul_tecnologia']}; }}

    QProgressBar {{ background: {c['fundo_claro']}; border: 0; border-radius: 4px; height: 8px; text-align: center; }}
    QProgressBar::chunk {{ background: {c['azul_tecnologia']}; border-radius: 4px; }}

    QToolTip {{ background: {c['noite']}; color: #FFFFFF; border: 1px solid {c['azul_tecnologia']}; padding: 6px; }}
    """


def aplicar_tema(app: QtWidgets.QApplication, escuro: bool = False) -> dict:
    """Carrega as fontes e aplica o estilo. Devolve o dicionário de cores usado."""
    carregar_fontes()
    c = CORES_ESCURO if escuro else CORES
    app.setStyle("Fusion")
    app.setFont(QtGui.QFont(FONTE_TEXTO, 10))
    app.setStyleSheet(folha_de_estilo(c))
    return c


# ------------------------------------------------------------------ cartão ("janela" do site)
class Cartao(QtWidgets.QFrame):
    """Cartão branco igual aos do site.

    - cantos arredondados (raio 20 px) e borda fina de 1 px (#DCE6F5);
    - sombra larga e muito suave, que some aos poucos (não tem linha dura);
    - opcional: "cantos de mira" azul-claros que aparecem ao passar o mouse.
    """

    def __init__(self, parent=None, raio: int = 20, cantos_de_mira: bool = True, cores: dict = CORES):
        super().__init__(parent)
        self._c = cores
        self._raio = raio
        self._mira = cantos_de_mira
        self._progresso = 0.0  # 0 = sem mira, 1 = mira visível
        self.setObjectName("cartao")
        self.setAttribute(QtCore.Qt.WA_Hover, True)
        self.setStyleSheet(
            f"#cartao {{ background: {cores['superficie']}; border: 1px solid {cores['borda']}; border-radius: {raio}px; }}"
        )
        sombra = QtWidgets.QGraphicsDropShadowEffect(self)
        sombra.setBlurRadius(30)  # CSS: 0 10px 30px rgba(3,35,92,.12)
        sombra.setOffset(0, 8)
        sombra.setColor(QtGui.QColor(3, 35, 92, 30))
        self.setGraphicsEffect(sombra)
        self._anim = QtCore.QVariantAnimation(self, duration=250)
        self._anim.valueChanged.connect(self._ao_animar)

    def _ao_animar(self, valor):
        self._progresso = float(valor)
        self.update()

    def _animar_para(self, alvo: float):
        self._anim.stop()
        self._anim.setStartValue(self._progresso)
        self._anim.setEndValue(alvo)
        self._anim.start()

    def enterEvent(self, e):
        if self._mira:
            self._animar_para(1.0)
        super().enterEvent(e)

    def leaveEvent(self, e):
        if self._mira:
            self._animar_para(0.0)
        super().leaveEvent(e)

    def paintEvent(self, e):
        super().paintEvent(e)
        if self._progresso <= 0:
            return
        desenhar_cantos_de_mira(self, self._c["azul_claro"], self._progresso)


def desenhar_cantos_de_mira(widget: QtWidgets.QWidget, cor: str, progresso: float = 1.0,
                            tamanho: int = 12, espessura: int = 2) -> None:
    """Os 4 cantos em "L" do site (.tick:hover). Recuo vai de 8 px para 5 px na animação."""
    p = QtGui.QPainter(widget)
    p.setRenderHint(QtGui.QPainter.Antialiasing, False)
    q = QtGui.QColor(cor)
    q.setAlphaF(max(0.0, min(1.0, progresso)))
    recuo = round(8 - 3 * progresso)
    r = widget.rect().adjusted(recuo, recuo, -recuo, -recuo)
    L, T, R, B = r.left(), r.top(), r.right() + 1, r.bottom() + 1
    for x, y, dx, dy in ((L, T, 1, 1), (R, T, -1, 1), (L, B, 1, -1), (R, B, -1, -1)):
        p.fillRect(QtCore.QRect(x if dx > 0 else x - tamanho, y if dy > 0 else y - espessura, tamanho, espessura), q)
        p.fillRect(QtCore.QRect(x if dx > 0 else x - espessura, y if dy > 0 else y - tamanho, espessura, tamanho), q)
    p.end()


# ------------------------------------------------------------------ faixa escura com grade que "some"
class FaixaDestaque(QtWidgets.QFrame):
    """Painel escuro do site (faixa "Qualidade e confiança" / topo das páginas).

    Fundo em degradê Azul Confiança -> Azul Tecnologia, cantos de 28 px e uma
    grade de linhas finas (44 px) que vai sumindo para a esquerda, dando a
    sensação de que continua "infinitamente" para fora do quadro.
    """

    def __init__(self, parent=None, raio: int = 28, passo: int = 44, cores: dict = CORES):
        super().__init__(parent)
        self._raio, self._passo = raio, passo
        self._ini, self._fim = QtGui.QColor(cores["faixa_ini"]), QtGui.QColor(cores["faixa_fim"])

    def paintEvent(self, e):
        p = QtGui.QPainter(self)
        p.setRenderHint(QtGui.QPainter.Antialiasing)
        w, h = self.width(), self.height()
        caminho = QtGui.QPainterPath()
        caminho.addRoundedRect(QtCore.QRectF(self.rect()), self._raio, self._raio)
        p.setClipPath(caminho)
        # CSS: linear-gradient(120deg, #03235C 0%, #0662E6 100%)
        g = QtGui.QLinearGradient(0, 0, w, h * 0.6)
        g.setColorAt(0, self._ini)
        g.setColorAt(1, self._fim)
        p.fillPath(caminho, g)
        # grade: linhas brancas 8% que aparecem da esquerda (30%) para a direita (100%)
        grade = QtGui.QImage(w, h, QtGui.QImage.Format_ARGB32_Premultiplied)
        grade.fill(QtCore.Qt.transparent)
        gp = QtGui.QPainter(grade)
        gp.setPen(QtGui.QPen(QtGui.QColor(255, 255, 255, 20), 1))
        for x in range(0, w, self._passo):
            gp.drawLine(x, 0, x, h)
        for y in range(0, h, self._passo):
            gp.drawLine(0, y, w, y)
        mascara = QtGui.QLinearGradient(0, 0, w, 0)
        mascara.setColorAt(0.0, QtGui.QColor(0, 0, 0, 0))
        mascara.setColorAt(0.3, QtGui.QColor(0, 0, 0, 0))
        mascara.setColorAt(1.0, QtGui.QColor(0, 0, 0, 255))
        gp.setCompositionMode(QtGui.QPainter.CompositionMode_DestinationIn)
        gp.fillRect(grade.rect(), mascara)
        gp.end()
        p.drawImage(0, 0, grade)
        p.end()
        super().paintEvent(e)


# ------------------------------------------------------------------ janela sem a barra do Windows ("borda infinita")
class BotaoJanela(QtWidgets.QAbstractButton):
    """Botão de minimizar / maximizar / restaurar / fechar desenhado à mão (traço fino branco)."""

    LARGURA, ALTURA = 46, 34

    def __init__(self, tipo: str, cor_icone: str = "#FFFFFF", parent=None):
        super().__init__(parent)
        self.tipo = tipo  # "min", "max", "restaurar" ou "fechar"
        self._cor = QtGui.QColor(cor_icone)
        self.setFixedSize(self.LARGURA, self.ALTURA)
        self.setCursor(QtCore.Qt.ArrowCursor)
        self.setFocusPolicy(QtCore.Qt.NoFocus)
        self.setAttribute(QtCore.Qt.WA_Hover, True)
        self.setToolTip({"min": "Minimizar", "max": "Maximizar", "restaurar": "Restaurar", "fechar": "Fechar"}[tipo])

    def paintEvent(self, e):
        p = QtGui.QPainter(self)
        p.setRenderHint(QtGui.QPainter.Antialiasing)
        hover, apertado = self.underMouse(), self.isDown()
        if self.tipo == "fechar" and (hover or apertado):
            p.fillRect(self.rect(), QtGui.QColor("#B42318" if apertado else CORES["erro"]))
        elif hover or apertado:
            p.fillRect(self.rect(), QtGui.QColor(255, 255, 255, 46 if apertado else 26))
        p.setPen(QtGui.QPen(self._cor, 1.3, QtCore.Qt.SolidLine, QtCore.Qt.RoundCap, QtCore.Qt.RoundJoin))
        p.setBrush(QtCore.Qt.NoBrush)
        cx, cy, m = self.width() / 2, self.height() / 2, 5.0
        if self.tipo == "min":
            p.drawLine(QtCore.QPointF(cx - m, cy), QtCore.QPointF(cx + m, cy))
        elif self.tipo == "max":
            p.drawRoundedRect(QtCore.QRectF(cx - m, cy - m, 2 * m, 2 * m), 1.5, 1.5)
        elif self.tipo == "restaurar":
            p.drawRoundedRect(QtCore.QRectF(cx - m, cy - m + 2, 2 * m - 2, 2 * m - 2), 1.5, 1.5)
            p.drawPolyline(QtGui.QPolygonF([QtCore.QPointF(cx - m + 2, cy - m), QtCore.QPointF(cx + m, cy - m),
                                            QtCore.QPointF(cx + m, cy + m - 2)]))
        else:
            p.drawLine(QtCore.QPointF(cx - m, cy - m), QtCore.QPointF(cx + m, cy + m))
            p.drawLine(QtCore.QPointF(cx + m, cy - m), QtCore.QPointF(cx - m, cy + m))
        p.end()


class BarraTitulo(QtWidgets.QFrame):
    """Barra superior própria: mesma cor do cabeçalho, sem linha de separação.

    Arrastar move a janela (com o "encaixe" do Windows nas bordas da tela),
    dois cliques maximizam/restauram. Coloque logo e textos em `self.area`.
    """

    def __init__(self, janela: QtWidgets.QWidget, cores: dict = CORES):
        super().__init__(janela)
        self._janela = janela
        self.setObjectName("barraTitulo")
        self.setStyleSheet(f"#barraTitulo {{ background: {cores['noite']}; border: 0; }} #barraTitulo QLabel {{ color: #FFFFFF; background: transparent; }}")
        lay = QtWidgets.QHBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)
        self.area = QtWidgets.QHBoxLayout()
        self.area.setContentsMargins(24, 12, 16, 12)
        self.area.setSpacing(12)
        lay.addLayout(self.area, 1)
        botoes = QtWidgets.QHBoxLayout()
        botoes.setSpacing(0)
        self.bt_min = BotaoJanela("min")
        self.bt_max = BotaoJanela("max")
        self.bt_fechar = BotaoJanela("fechar")
        for b in (self.bt_min, self.bt_max, self.bt_fechar):
            botoes.addWidget(b, 0, QtCore.Qt.AlignTop)
        lay.addLayout(botoes)
        self.bt_min.clicked.connect(janela.showMinimized)
        self.bt_max.clicked.connect(self.alternar_maximizar)
        self.bt_fechar.clicked.connect(janela.close)

    def alternar_maximizar(self):
        if self._janela.isMaximized():
            self._janela.showNormal()
        else:
            self._janela.showMaximized()

    def atualizar_botao(self):
        self.bt_max.tipo = "restaurar" if self._janela.isMaximized() else "max"
        self.bt_max.setToolTip("Restaurar" if self._janela.isMaximized() else "Maximizar")
        self.bt_max.update()

    def _no_botao(self, pos) -> bool:
        return isinstance(self.childAt(pos), (QtWidgets.QAbstractButton, QtWidgets.QLineEdit))

    def mousePressEvent(self, e):
        if e.button() == QtCore.Qt.LeftButton and not self._no_botao(e.pos()):
            self._origem = e.globalPos() - self._janela.frameGeometry().topLeft()
            self._clique = e.globalPos()
        super().mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if getattr(self, "_origem", None) is not None and e.buttons() & QtCore.Qt.LeftButton:
            if (e.globalPos() - self._clique).manhattanLength() < QtWidgets.QApplication.startDragDistance():
                return
            alca = self._janela.windowHandle()
            # Qt 5.15+: o próprio Windows move a janela (encaixe nas bordas, arrastar maximizada restaura)
            if alca is not None and alca.startSystemMove():
                self._origem = None
                return
            if not self._janela.isMaximized():
                self._janela.move(e.globalPos() - self._origem)
        super().mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        self._origem = None
        super().mouseReleaseEvent(e)

    def mouseDoubleClickEvent(self, e):
        if e.button() == QtCore.Qt.LeftButton and not self._no_botao(e.pos()):
            self.alternar_maximizar()
        super().mouseDoubleClickEvent(e)


class JanelaSemBorda(QtWidgets.QWidget):
    """Janela "borda infinita": sem a barra de título do Windows.

    A cor do cabeçalho vai de ponta a ponta, sem separação, com botões de
    minimizar/maximizar/fechar próprios. Mantém arrastar, encaixe do Windows,
    dois cliques para maximizar e redimensionar pelas bordas (6 px).

        janela = JanelaSemBorda(cores=cores, titulo="Gerador de Listagem")
        janela.barra.area.addWidget(meu_logo)      # logo/textos na barra
        janela.corpo.addWidget(meu_conteudo)       # conteúdo da janela
    """

    MARGEM_REDIM = 6

    def __init__(self, parent=None, cores: dict = CORES, titulo: str = "Datarestore"):
        super().__init__(parent)
        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.FramelessWindowHint
                            | QtCore.Qt.WindowMinMaxButtonsHint | QtCore.Qt.WindowSystemMenuHint)
        self.setWindowTitle(titulo)  # continua aparecendo na barra de tarefas e no Alt+Tab
        self.setObjectName("fundo")
        lay = QtWidgets.QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)
        self.barra = BarraTitulo(self, cores)
        lay.addWidget(self.barra)
        self.corpo = QtWidgets.QVBoxLayout()
        self.corpo.setContentsMargins(0, 0, 0, 0)
        lay.addLayout(self.corpo, 1)
        E = QtCore.Qt
        self._alcas = [_AlcaRedimensionar(self, b) for b in (
            E.LeftEdge, E.RightEdge, E.TopEdge, E.BottomEdge,
            E.LeftEdge | E.TopEdge, E.RightEdge | E.TopEdge, E.LeftEdge | E.BottomEdge, E.RightEdge | E.BottomEdge)]
        self._ajustes_windows_feitos = False

    # bordas arredondadas e sombra do Windows 11 (ignorado em outros sistemas)
    def showEvent(self, e):
        super().showEvent(e)
        if not self._ajustes_windows_feitos:
            self._ajustes_windows_feitos = True
            _ajustar_moldura_windows(int(self.winId()))

    def changeEvent(self, e):
        if e.type() == QtCore.QEvent.WindowStateChange:
            self.barra.atualizar_botao()
            self._posicionar_alcas()
        super().changeEvent(e)

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._posicionar_alcas()

    def _posicionar_alcas(self):
        """Faixas invisíveis de 6 px nas bordas e cantos, por cima de tudo, só para redimensionar."""
        m, w, h, E = self.MARGEM_REDIM, self.width(), self.height(), QtCore.Qt
        livre = not (self.isMaximized() or self.isFullScreen())
        for a in self._alcas:
            b = a.bordas
            x = 0 if b & E.LeftEdge else (w - m if b & E.RightEdge else m)
            y = 0 if b & E.TopEdge else (h - m if b & E.BottomEdge else m)
            larg = m if b & (E.LeftEdge | E.RightEdge) else w - 2 * m
            alt = m if b & (E.TopEdge | E.BottomEdge) else h - 2 * m
            a.setGeometry(x, y, larg, alt)
            a.setVisible(livre)
            a.raise_()


class _AlcaRedimensionar(QtWidgets.QWidget):
    def __init__(self, janela: QtWidgets.QWidget, bordas):
        super().__init__(janela)
        self.bordas = bordas
        E = QtCore.Qt
        if bordas in (E.LeftEdge | E.TopEdge, E.RightEdge | E.BottomEdge):
            self.setCursor(E.SizeFDiagCursor)
        elif bordas in (E.RightEdge | E.TopEdge, E.LeftEdge | E.BottomEdge):
            self.setCursor(E.SizeBDiagCursor)
        elif bordas in (E.LeftEdge, E.RightEdge):
            self.setCursor(E.SizeHorCursor)
        else:
            self.setCursor(E.SizeVerCursor)

    def mousePressEvent(self, e):
        alca = self.window().windowHandle()
        if e.button() == QtCore.Qt.LeftButton and alca is not None and alca.startSystemResize(self.bordas):  # Qt 5.15+
            e.accept()
            return
        super().mousePressEvent(e)


def _ajustar_moldura_windows(hwnd: int) -> None:
    """No Windows 11, devolve à janela sem borda os cantos arredondados e a sombra do sistema."""
    import sys
    if sys.platform != "win32":
        return
    try:
        import ctypes
        from ctypes import wintypes

        dwm = ctypes.windll.dwmapi
        preferencia = ctypes.c_int(2)  # DWMWCP_ROUND
        dwm.DwmSetWindowAttribute(wintypes.HWND(hwnd), 33, ctypes.byref(preferencia), ctypes.sizeof(preferencia))

        class MARGINS(ctypes.Structure):
            _fields_ = [("l", ctypes.c_int), ("r", ctypes.c_int), ("t", ctypes.c_int), ("b", ctypes.c_int)]

        dwm.DwmExtendFrameIntoClientArea(wintypes.HWND(hwnd), ctypes.byref(MARGINS(0, 0, 1, 0)))
    except Exception:  # Windows 10 ou sem DWM: segue sem cantos arredondados
        pass
