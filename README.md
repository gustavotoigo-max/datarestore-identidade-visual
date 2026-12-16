# Identidade visual Datarestore — guia para outros programas

Padrão visual do site datarestore.com.br, para usar em programas (ex.: Gerador de Listagem em PyQt), documentos e telas internas. Tudo aqui sai do código do site (repositório `datarestore-site`: `src/assets/css/main.css` e `src/assets/brand/`). Quando o site mudar a marca, atualize este repositório também. A página `/identidade-visual/` do site mostra o mesmo conteúdo de forma visual.

## Padrão de janela comum (Nexotool e Data Restore)

Todos os softwares saem em duas versões, uma por marca, com a mesma estrutura de janela. As medidas comuns e o que muda por marca estão em [`padrao/PADRAO-DE-JANELA.md`](padrao/PADRAO-DE-JANELA.md) e [`padrao/padrao-janela.json`](padrao/padrao-janela.json), arquivos idênticos nos dois repositórios de identidade.

## O que tem neste kit

| Pasta / arquivo | Conteúdo |
|---|---|
| `logos/svg/` | Logos originais em vetor (horizontal, vertical, compacto, símbolo, negativo, monocromático, animado) |
| `logos/png/` | Os mesmos logos em PNG com fundo transparente, em várias larguras (ex.: `logo-horizontal-1200px.png`) |
| `icones-app/` | Ícone de aplicativo (SVG e PNG de 16 a 512 px), `datarestore.ico` para Windows, favicons |
| `icones/ilustracao/claro` e `/escuro` | Os 34 ícones de serviço do site (48×48, SVG), para fundo claro e para fundo escuro |
| `icones/interface/` | 27 ícones pequenos de interface (setas, telefone, e-mail etc., 24×24, SVG) |
| `fontes/` | Montserrat, IBM Plex Sans e IBM Plex Mono em TTF + licenças (OFL, uso comercial livre) |
| `paleta.png` | Cartela de cores |
| `cores.json` | Todas as cores do tema claro e escuro, para qualquer linguagem |
| `qt/datarestore_tema.py` | Tema pronto para PyQt5: fontes, cores, botões, campos, janela sem a barra do Windows, cartões e faixa de destaque |
| `qt/exemplo.py` | Janela de exemplo (`python exemplo.py` ou `python exemplo.py escuro`) |
| `qt/exemplo-claro.png`, `qt/exemplo-escuro.png` | Como a janela de exemplo fica |

## Cores

| Nome | Hex | Uso |
|---|---|---|
| Azul Confiança | `#03235C` | Títulos, "DATA" do logo, cartões escuros |
| Azul Tecnologia | `#0662E6` | Botão principal, links, "RESTORE" do logo (hover `#0550C4`) |
| Azul Escudo | `#0A88F3` | Metade direita do escudo, destaques |
| Azul Claro | `#00AEF6` | Detalhes técnicos: cantos de mira, foco, pixels |
| Noite Laboratório | `#041A40` | Cabeçalhos, barras e faixas escuras |
| Fundo Claro | `#E8F4FF` | Fundos de destaque (variação mais leve: `#F3F8FF`) |
| Cinza Equilíbrio | `#5B6780` | Textos de apoio e legendas |
| Âmbar Plantão | `#FFB020` | **Somente** plantão 24h e avisos (texto sobre ele: `#2E1D00`) |

Apoio: texto `#14223D`, texto secundário `#4A5875`, bordas `#DCE6F5` (forte `#C9D6EA`), branco `#FFFFFF`, verde WhatsApp `#10844A`, erro `#D92D20`.

**Tema escuro** (opcional, segue o sistema): fundo `#0F141B`, superfície `#161C25`, bordas `#252F3D`, texto `#D3DAE4`, títulos `#EBEFF4`, azul dos botões `#3B7BDA`, azul claro `#86B3EC`. A lista completa está em `cores.json`.

Regras: azul é a cor da marca, o âmbar é só para urgência, e o verde só para WhatsApp. Não use vermelho como cor de destaque (fica só para erro).

## Tipografia

| Fonte | Peso | Uso |
|---|---|---|
| **Montserrat** | ExtraBold (800); Bold (700) em subtítulos | Títulos e a palavra DATARESTORE |
| **IBM Plex Sans** | Regular (400), Medium (500), SemiBold (600) em botões | Todo o texto corrido, campos, botões |
| **IBM Plex Mono** | SemiBold (600) | Números grandes (40.000, 98%) e "sobretítulos" em MAIÚSCULAS com espaçamento largo |

Se a fonte não estiver disponível, use Segoe UI (Windows). No Qt não é preciso instalar as fontes no computador: o tema carrega os TTF da pasta `fontes/`.

Quando "Datarestore" aparece num título, escreva **DATA** em Azul Confiança e **RESTORE** em Azul Tecnologia (em fundo escuro: branco + `#86B3EC`/`#BFE0FF`), em Montserrat ExtraBold maiúsculo.

## Logo

- **Horizontal** (`logo-horizontal`): padrão para cabeçalhos de programas e documentos.
- **Negativo** (`logo-horizontal-negativo`): sobre fundo escuro (Noite ou Azul Confiança).
- **Compacto** (sem "Recuperação de dados"): quando o logo fica pequeno (menos de ~160 px de largura).
- **Vertical**: capas e telas de abertura.
- **Símbolo** (só o escudo): ícone de programa, favicon, espaços quadrados.
- **Mono branco / mono azul**: fundos coloridos ou impressão em uma cor.

Recomendações (não há manual oficial além deste):
- Deixe em volta do logo uma margem livre de pelo menos a altura do "D" de DATA.
- Não mude as cores, não estique, não aplique sombra nem contorno no logo.
- Em programas, prefira o **SVG** (fica nítido em qualquer tamanho e em telas com zoom). Use PNG só onde SVG não funciona (Word, e-mail).
- Ícone do programa no Windows: `icones-app/datarestore.ico`.

## Ícones

Traço arredondado de 2,4 px (grade 48) na cor Azul Confiança, com preenchimentos em Azul Tecnologia, Azul Claro e `#DCEBFF`. Em fundo escuro use a pasta `escuro` (traço branco). Os ícones de interface são linha simples de 2 px (grade 24).

## Janela "borda infinita" (sem a barra do Windows)

É o padrão das janelas dos programas Datarestore. A janela **não usa a barra de título padrão do Windows**: o cabeçalho escuro (Noite `#041A40`) vai de uma borda à outra, sem linha nem mudança de cor entre a "barra de título" e o cabeçalho, e o logo fica nele. Os botões de minimizar, maximizar e fechar são próprios.

| Item | Padrão |
|---|---|
| Barra superior | mesma cor do cabeçalho (`#041A40`; tema escuro `#0B0F15`), sem borda inferior; logo negativo à esquerda, nome do programa à direita |
| Botões da janela | 46 × 34 px, colados no canto superior direito, ícones de traço fino branco (1,3 px, 10 px de lado): traço (minimizar), quadrado (maximizar), dois quadrados (restaurar), X (fechar) |
| Passar o mouse | minimizar/maximizar: fundo branco a 10% (apertado 18%); fechar: fundo vermelho `#D92D20` (apertado `#B42318`) |
| Arrastar | segurando em qualquer ponto livre da barra; usa o arraste do Windows, então o encaixe nas bordas da tela (Aero Snap) continua funcionando |
| Dois cliques na barra | maximiza / restaura |
| Redimensionar | pelas 4 bordas e 4 cantos (faixa invisível de 6 px, com o cursor de redimensionar) |
| Cantos e sombra | no Windows 11 a janela mantém os cantos arredondados e a sombra do sistema; no Windows 10 fica com cantos retos |
| Barra de tarefas / Alt+Tab | continuam mostrando o nome e o ícone do programa |

**No Qt/PyQt5** use `JanelaSemBorda` do `qt/datarestore_tema.py` (precisa do PyQt5 5.15 ou mais novo):

```python
from datarestore_tema import aplicar_tema, JanelaSemBorda
cores = aplicar_tema(app)
janela = JanelaSemBorda(cores=cores, titulo="Gerador de Listagem")
janela.setWindowIcon(QtGui.QIcon("datarestore.ico"))
janela.barra.area.addWidget(meu_logo)      # logo e textos vão na barra
janela.corpo.addWidget(meu_conteudo)       # resto da janela
janela.show()
```

Como funciona: a janela é criada com `Qt.FramelessWindowHint` (tira a moldura do Windows); a `BarraTitulo` chama `windowHandle().startSystemMove()` ao arrastar; 8 faixas transparentes nas bordas chamam `startSystemResize()`; `BotaoJanela` desenha os ícones com `QPainter`; e, no Windows 11, `DwmSetWindowAttribute` (cantos arredondados) e `DwmExtendFrameIntoClientArea` (sombra) devolvem o acabamento do sistema. Em janelas de diálogo pequenas (avisos, confirmações) pode-se usar o mesmo padrão sem o botão de maximizar.

**Em outras tecnologias**: Electron (`frame: false` + região `-webkit-app-region: drag`), WPF (`WindowChrome` com `CaptionHeight`), WinForms (`FormBorderStyle.None` + `WM_NCHITTEST`). As cores e os botões seguem a tabela acima.

## Cartões e painéis

Dentro da janela, o site não usa moldura grossa nem linha preta em nenhum quadro: canto bem arredondado, borda fina quase da cor do fundo e uma sombra larga e fraca que some aos poucos. São três padrões:

### 1. Cartão claro (padrão de toda "janela")

| Propriedade | Valor no site |
|---|---|
| Fundo | branco `#FFFFFF` (sobre fundo `#F3F8FF` ou branco) |
| Borda | 1 px `#DCE6F5` |
| Raio do canto | 16 a 24 px (cartões 20 px; blocos grandes 24–28 px; botões e campos 12 px) |
| Sombra normal | `0 1px 2px rgba(3,35,92,.06), 0 4px 14px rgba(3,35,92,.06)` |
| Sombra ao passar o mouse / janela em destaque | `0 10px 30px rgba(3,35,92,.12)` e o cartão sobe 3 px |
| Espaço interno | 22 a 32 px |

A sombra é **azul-marinho bem transparente** (não preta) e com desfoque grande. É isso que faz a borda "sumir" no fundo.

### 2. Cantos de mira (toque tecnológico)

Ao passar o mouse, aparecem 4 cantos em "L" em Azul Claro `#00AEF6` dentro do cartão: cada perna tem 12 px de comprimento e 2 px de espessura, a 8 px da borda, e em 0,25 s eles aparecem e se aproximam para 5 px da borda. No site é a classe `.tick` (feita só com 8 degradês de cor sólida no `::after`). Em quadros escuros com foto, os cantos ficam fixos (22 px, 2 px, raio 6 px).

### 3. Faixa / painel escuro com grade que some

Fundo em degradê de 120° de `#03235C` para `#0662E6`, canto de 28 px, e por cima uma grade de linhas brancas a 8% de opacidade a cada 44 px. A grade é invisível do lado esquerdo e vai aparecendo até a direita (máscara de 30% a 100%), parecendo continuar para fora do quadro. Variação no topo das páginas: fundo Noite `#041A40` com grade azul `rgba(76,155,255,.08)` a cada 56 px.

### Como reproduzir

**CSS / HTML** (copiar como está):

```css
.cartao{background:#fff;border:1px solid #DCE6F5;border-radius:20px;padding:26px;
  box-shadow:0 1px 2px rgba(3,35,92,.06),0 4px 14px rgba(3,35,92,.06);transition:box-shadow .25s,transform .25s}
.cartao:hover{box-shadow:0 10px 30px rgba(3,35,92,.12);transform:translateY(-3px)}
/* cantos de mira: ver ".tick" em src/assets/css/main.css */
.faixa{position:relative;overflow:hidden;border-radius:28px;color:#fff;background:linear-gradient(120deg,#03235C,#0662E6)}
.faixa::before{content:"";position:absolute;inset:0;
  background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);
  background-size:44px 44px;mask-image:linear-gradient(90deg,transparent 30%,#000)}
```

**Qt / PyQt5**: o QSS do Qt não tem `box-shadow` nem máscara, então o arquivo `qt/datarestore_tema.py` faz assim:
- **Cartão** (`Cartao`): `QFrame` com QSS `background:#fff; border:1px solid #DCE6F5; border-radius:20px` + `QGraphicsDropShadowEffect` (desfoque 30, deslocamento 0,8, cor `rgba(3,35,92,30)`). Os cantos de mira são desenhados no `paintEvent` com uma animação de 250 ms quando o mouse entra.
- **Faixa** (`FaixaDestaque`): desenha o degradê com `QLinearGradient`, recorta os cantos com `QPainterPath.addRoundedRect` e pinta a grade numa imagem com máscara `CompositionMode_DestinationIn`.
- **Botões e campos**: via QSS, com raio de 12 px, borda de 1,5 px e foco azul. Use `objectName` `primario` (azul) ou `plantao` (âmbar) nos botões; `titulo`, `subtitulo`, `sobretitulo`, `apoio` e `numero` nos rótulos.

```python
from datarestore_tema import aplicar_tema, Cartao, FaixaDestaque
app = QtWidgets.QApplication(sys.argv)
cores = aplicar_tema(app)            # aplicar_tema(app, escuro=True) para o tema escuro
cartao = Cartao(cores=cores)         # coloque layouts e campos dentro, como num QFrame
QtWidgets.QPushButton("Publicar", objectName="primario")
```

Cuidados no Qt: a sombra precisa de uns 20 px de margem livre em volta do cartão, senão fica cortada. Não aplique `QGraphicsDropShadowEffect` em dezenas de widgets ao mesmo tempo (fica lento): use só nos cartões principais.

**Outros programas** (Word, PowerPoint, Delphi, C# etc.): retângulo arredondado branco, contorno de 0,75 pt `#DCE6F5`, sombra externa azul-marinho `#03235C` com 10–12% de opacidade, desfoque 20–30 px, distância 6–8 px para baixo.

## Botões e campos (resumo)

| Elemento | Padrão |
|---|---|
| Botão principal | fundo `#0662E6`, texto branco, IBM Plex Sans 600, raio 12 px, altura 44–50 px; hover `#0550C4` |
| Botão secundário | fundo branco, borda 1,5 px `#C9D6EA`, texto `#03235C`; hover borda e texto `#0662E6` |
| Botão plantão | fundo `#FFB020`, texto `#2E1D00`, peso 700 |
| Campo de texto | fundo branco, borda 1,5 px `#C9D6EA`, raio 12 px; foco: borda `#0662E6` |
| Barra de progresso | trilho `#E8F4FF`, preenchimento `#0662E6`, cantos arredondados |
| Sobretítulo | IBM Plex Mono 600, MAIÚSCULAS, espaçamento largo, `#0662E6`, com um quadradinho `#00AEF6` antes |
