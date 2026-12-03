# Gera selecao.html (versão com fotos) para o Luciano Folle.
# Preços: cheio = compare-at do site, cartão = preço atual do site, Pix = cartão -10% arredondado para baixo (final 0 ou 5).
from pathlib import Path

def pix(v):
    return int(v * 0.9 // 5 * 5)

def brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# (imagem, nome, produtor, origem, cheio ou None, cartão, selo)
PROMO = [
    ("ln-fontanafredda", "Langhe Nebbiolo 2021", "Fontanafredda", "Itália, Piemonte (Langhe)", 279, 237, None),
    ("ln-verduno", "Langhe Nebbiolo 2023", "Castello di Verduno", "Itália, Piemonte (Langhe)", 289, 246, None),
    ("ln-mario-costa", "Langhe Nebbiolo 2024", "Mario Costa", "Itália, Piemonte (Langhe)", 299, 269, None),
    ("origines-bichot", "Origines Pinot Noir 2023", "Albert Bichot", "França, Borgonha", 349, 279, None),
    ("battaglione-2019", "Barbera d'Asti Battaglione 2019", "Ratti", "Itália, Piemonte (Asti)", 359, 289, None),
    ("franz-haas", "Pinot Nero 2021", "Franz Haas", "Itália, Alto Adige", 429, 309, "92 pts James Suckling"),
    ("barbera-massolino", "Barbera d'Alba 2024", "Massolino", "Itália, Piemonte (Alba)", 459, 399, None),
    ("sul-vulcano", "Sul Vulcano Etna Rosso 2021", "Donnafugata", "Itália, Sicília (Etna)", 459, 399, "93 pts Adega"),
    ("terre-nere", "Etna Rosso 2022", "Tenuta delle Terre Nere", "Itália, Sicília (Etna)", 579, 499, None),
    ("petit-clos-pn", "Petit Clos Pinot Noir 2023", "Bodega Garzón", "Uruguai, Maldonado", 599, 519, None),
    ("pommard", "Pommard 2022", "Albert Bichot", "França, Borgonha (Côte de Beaune)", 899, 719, None),
]
OUTROS = [
    ("mondavi-pn", "Pinot Noir 2024", "Robert Mondavi", "EUA, Califórnia", None, 229, None),
    ("chionetti", "Dogliani San Luigi 2023", "Chionetti", "Itália, Piemonte (Dogliani)", None, 249, None),
    ("beaujolais", "Beaujolais Villages 2024", "Louis Jadot", "França, Beaujolais", None, 259, None),
    ("campot", "Dolcetto d'Alba Campot 2023", "Castello di Verduno", "Itália, Piemonte (Alba)", None, 269, None),
    ("clerico", "Capisme-e Langhe Nebbiolo 2023", "Domenico Clerico", "Itália, Piemonte (Langhe)", None, 319, "92 pts Robert Parker"),
    ("beaune", "Beaune 2023", "Albert Bichot", "França, Borgonha (Côte de Beaune)", None, 369, None),
]
ESPUMANTES = [
    ("cg-nature", "Nature", "Cave Geisse", "Brasil, Serra Gaúcha (Pinto Bandeira)", None, 209, None),
    ("cg-rose-brut", "Rosé Brut", "Cave Geisse", "Brasil, Serra Gaúcha (Pinto Bandeira)", None, 229, None),
    ("cg-bdb", "Blanc de Blanc", "Cave Geisse", "Brasil, Serra Gaúcha (Pinto Bandeira)", None, 239, None),
    ("cg-extra-brut-rose", "Extra Brut Rosé", "Cave Geisse", "Brasil, Serra Gaúcha (Pinto Bandeira)", None, 269, None),
    ("calcarius", "Arinto Bolhas 2023", "Calcarius", "Portugal, Lisboa (Bucelas)", None, 229, None),
    ("valduga", "130 Brut Blanc de Noir", "Casa Valduga", "Brasil, Serra Gaúcha (Vale dos Vinhedos)", None, 239, None),
    ("vivanco", "Cuvée Inédita Extra Brut", "Vivanco", "Espanha, Rioja Alta", None, 299, None),
]
CHAMPANHE = [
    ("taittinger", "Réserve Brut", "Taittinger", "França, Champagne", 699, 599, None),
]


def card(img, nome, prod, orig, cheio, cartao, selo):
    ant = f'<s>{brl(cheio)}</s>' if cheio else ''
    tag = '<span class="tag">Promoção</span>' if cheio else ''
    selo_html = f'<div class="selo">{selo}</div>' if selo else ''
    return f'''<div class="card">
      <div class="foto">{tag}<img src="imagens/{img}.jpg" alt="{nome}"></div>
      <div class="nome">{nome}</div>
      <div class="prod">{prod}</div>
      <div class="orig">{orig}</div>
      {selo_html}
      <div class="precos">{ant}<div class="cartao">{brl(cartao)} <small>cartão</small></div><div class="pix">{brl(pix(cartao))} <small>Pix</small></div></div>
    </div>'''


def grade(itens):
    return '<div class="grade">' + "\n".join(card(*i) for i in itens) + '</div>'


def pagina(conteudo, n, total, rodape="comnéctar · vinhos com curadoria"):
    return f'''<div class="pagina">
  <div class="cabecalho">
    <div class="logo"><img src="../../dados/comnectar-transparente.png" alt="comnéctar"></div>
    <div class="ref">Seleção para Luciano Folle</div>
  </div>
  {conteudo}
  <div class="rodape"><span>{rodape}</span><span>{n} / {total}</span></div>
</div>'''


CSS = """
  @page { size: A4; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Rubik', sans-serif; color: #000; background: #FFF; }
  .pagina { width: 210mm; height: 297mm; padding: 14mm 18mm; position: relative; page-break-after: always; overflow: hidden; }
  .pagina:last-child { page-break-after: auto; }
  .serif { font-family: 'Geotipe', 'Palatino Linotype', Georgia, serif; font-weight: 400; }

  .cabecalho { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8mm; }
  .logo { width: 130px; height: 31px; overflow: hidden; position: relative; }
  .logo img { position: absolute; width: 230.3px; left: -50.2px; top: -49.3px; }
  .cabecalho .ref { font-size: 11px; letter-spacing: 1.5px; text-transform: uppercase; color: #991356; font-weight: 500; }

  .kicker { font-size: 12px; letter-spacing: 2px; text-transform: uppercase; color: #991356; font-weight: 500; margin-bottom: 3mm; }
  h1 { font-size: 34px; line-height: 1.1; margin-bottom: 3mm; }
  .intro { font-size: 13.5px; line-height: 1.55; margin-bottom: 6mm; }

  .destaque { display: flex; align-items: center; gap: 6mm; background: #000; color: #FFF; border-radius: 10px; padding: 4mm 6mm; margin-bottom: 7mm; }
  .destaque.vinho { background: #991356; margin-top: -3mm; }
  .destaque .garrafa { background: #FFF; border-radius: 8px; width: 22mm; height: 34mm; display: flex; align-items: center; justify-content: center; flex: none; }
  .destaque .garrafa img { height: 30mm; }
  .destaque .txt { flex: 1; }
  .destaque .r { font-size: 11px; letter-spacing: 1.5px; text-transform: uppercase; opacity: .8; margin-bottom: 1.5mm; }
  .destaque .nome { font-size: 23px; }
  .destaque .orig { font-size: 12px; opacity: .8; margin-top: 1mm; }
  .destaque .precos { text-align: right; white-space: nowrap; }
  .destaque .ant { font-size: 13px; text-decoration: line-through; opacity: .55; }
  .destaque .cartao { font-size: 15px; margin: .5mm 0; }
  .destaque .pix { font-size: 26px; font-weight: 500; }
  .destaque .pix small { font-size: 12px; font-weight: 400; opacity: .8; margin-right: 1.5mm; }

  .secao { margin-bottom: 6mm; }
  .grade { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4mm; }
  .card { border: 1px solid rgba(0,0,0,0.1); border-radius: 10px; padding: 3mm 3mm 3.5mm; display: flex; flex-direction: column; }
  .foto { height: 36mm; display: flex; align-items: center; justify-content: center; position: relative; margin-bottom: 2.5mm; }
  .foto img { max-height: 36mm; max-width: 100%; }
  .tag { position: absolute; top: 0; left: 0; font-size: 8.5px; letter-spacing: 1px; text-transform: uppercase; color: #FFF; background: #991356; border-radius: 3px; padding: .6mm 1.5mm; }
  .card .nome { font-size: 12.5px; line-height: 1.25; font-weight: 500; }
  .card .prod { font-size: 11.5px; margin-top: .5mm; }
  .card .orig { font-size: 10px; color: rgba(0,0,0,0.55); margin-top: .8mm; line-height: 1.3; }
  .card .selo { font-size: 9.5px; color: #991356; margin-top: 1mm; font-weight: 500; }
  .card .precos { margin-top: auto; padding-top: 2.5mm; border-top: 1px solid rgba(0,0,0,0.08); }
  .card .precos s { display: block; font-size: 10.5px; color: rgba(0,0,0,0.4); }
  .card .cartao { font-size: 12.5px; margin-top: .5mm; }
  .card .pix { font-size: 15px; font-weight: 500; color: #991356; margin-top: .5mm; }
  .card small { font-size: 9.5px; font-weight: 400; color: rgba(0,0,0,0.5); }

  .rodape { line-height: 1.5; position: absolute; bottom: 10mm; left: 18mm; right: 18mm; display: flex; justify-content: space-between; align-items: center; font-size: 10.5px; border-top: 1px solid rgba(0,0,0,0.1); padding-top: 3mm; }
"""

p1 = f'''
  <div class="kicker">Dezembro de 2026</div>
  <h1 class="serif">Tintos leves, espumantes e champanhe</h1>
  <p class="intro">Luciano, separamos aqui o que temos de melhor no perfil que você comentou: tintos mais leves e frescos, os espumantes da Cave Geisse e um champanhe para as festas. Incluímos também o Barolo da Fontanafredda, que você pediu. Os preços já estão com a promoção do site, e no Pix tem mais 10% de desconto.</p>

  <div class="destaque">
    <div class="garrafa"><img src="imagens/barolo-fontanafredda.jpg" alt="Barolo Fontanafredda"></div>
    <div class="txt">
      <div class="r">O Barolo que você pediu</div>
      <div class="nome serif">Barolo 2021, Fontanafredda</div>
      <div class="orig">Itália, Piemonte (Barolo)</div>
    </div>
    <div class="precos">
      <div class="ant">{brl(599)}</div>
      <div class="cartao">{brl(399)} no cartão</div>
      <div class="pix"><small>no Pix</small>{brl(pix(399))}</div>
    </div>
  </div>

  <div class="destaque vinho">
    <div class="garrafa"><img src="imagens/taittinger.jpg" alt="Taittinger Réserve Brut"></div>
    <div class="txt">
      <div class="r">Champanhe para as festas</div>
      <div class="nome serif">Taittinger Réserve Brut</div>
      <div class="orig">França, Champagne</div>
    </div>
    <div class="precos">
      <div class="ant">{brl(699)}</div>
      <div class="cartao">{brl(599)} no cartão</div>
      <div class="pix"><small>no Pix</small>{brl(pix(599))}</div>
    </div>
  </div>

  <div class="secao">
    <div class="kicker">Tintos leves em promoção</div>
    {grade(PROMO[:4])}
  </div>
'''

p2 = f'''
  <div class="secao">
    <div class="kicker">Tintos leves em promoção</div>
    {grade(PROMO[4:])}
  </div>
'''

p3 = f'''
  <div class="secao">
    <div class="kicker">Outros tintos leves</div>
    {grade(OUTROS)}
  </div>
'''

p4 = f'''
  <div class="secao">
    <div class="kicker">Espumantes</div>
    {grade(ESPUMANTES)}
  </div>
'''

final = ("Preços por garrafa. Pix com 10% de desconto. Frete grátis acima de R$ 1.000,00.<br>"
         "Valores válidos em dezembro de 2026, sujeitos à disponibilidade de estoque.")

html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Seleção de vinhos · Luciano Folle</title>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;500;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{pagina(p1, 1, 4)}
{pagina(p2, 2, 4)}
{pagina(p3, 3, 4)}
{pagina(p4, 4, 4, final)}
</body>
</html>
'''

Path(__file__).with_name("selecao.html").write_text(html, encoding="utf-8")
print("selecao.html gerado")
