#!/usr/bin/env python3
"""Gera tokens, logo, ícones, componentes e modelos do design system da GFMX Labs.

Os valores marcados como "site" vêm de src/styles/global.css, labs.css e Button.astro.
Uso:  pip install fonttools uharfbuzz
      CHROME=/caminho/do/chrome python3 _fonte/gerar.py
"""
import json, os, struct, subprocess, tempfile
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

R = Path(__file__).resolve().parent.parent
CHROME = os.environ.get('CHROME', 'google-chrome')
FONTE = R / 'fontes/Outfit-Variavel.ttf'

# ───────────────────────── Tokens ─────────────────────────
# nome: (escuro, claro, uso)
CORES = {
    'void': ('#0a0a0a', '#ffffff', 'Fundo principal'),
    'carbono': ('#141414', '#f7f7f7', 'Fundo alternado'),
    'superficie': ('#161616', '#fafafa', 'Cards e tiles'),
    'superficie-2': ('#1c1c1c', '#efefef', 'Chip de categoria e aviso flutuante'),
    'campo': ('#0f0f0f', '#ffffff', 'Campos e palco das demonstrações'),
    'grafite': ('#262626', '#d8d8d8', 'Divisória forte'),
    'linha': ('#ececec14', '#1717171f', 'Borda padrão'),
    'linha-forte': ('#ececec29', '#1717174d', 'Borda do botão secundário'),
    'cinza': ('#8a8a8a', '#565656', 'Texto secundário'),
    'osso': ('#ececec', '#171717', 'Texto principal, logo e botão primário'),
    'destaque-superficie': ('#ececec', '#ededed', 'Tile de destaque'),
    'destaque-titulo': ('#0a0a0a', '#0a0a0a', 'Título no tile de destaque'),
    'destaque-texto': ('#3a3a3a', '#3a3a3a', 'Texto no tile de destaque'),
    'destaque-cinza': ('#6b6b6b', '#6b6b6b', 'Primeira parte do título sobre osso (novo)'),
    'sinal': ('#ff4f00', '#a83b13', 'Acento: conclusão e erro'),
    'disponivel': ('#61db9b', '#126b43', 'Status Disponível'),
}
ESPACO = {'1': 4, '2': 8, '3': 12, '4': 16, '5': 20, '6': 24, '8': 32, '10': 40, '14': 56, '20': 80, '24': 96, '44': 176}
RAIO = {'sm': 8, 'md': 12, 'lg': 16, 'xl': 20, '2xl': 24, 'pilula': 999}
# nome: (css, peso, tracking em, entrelinha)
TIPO = {
    'display': ('clamp(2.5rem, 1rem + 6vw, 6.5rem)', 700, -.045, .96),
    'secao': ('clamp(2rem, 1.35rem + 2.4vw, 3.5rem)', 600, -.03, 1.04),
    'grupo': ('clamp(1.75rem, 1.2rem + 1.5vw, 2.5rem)', 600, -.025, 1.1),
    'card': ('clamp(1.375rem, 1.2rem + .6vw, 1.75rem)', 600, -.02, 1.15),
    'apoio': ('clamp(1.125rem, 1rem + .55vw, 1.375rem)', 400, 0, 1.5),
    'corpo': ('1.0625rem', 400, 0, 1.6),
    'pequeno': ('.9375rem', 400, 0, 1.55),
    'interface': ('.875rem', 500, 0, 1.43),
    'rotulo': ('.75rem', 500, .14, 1.2),
}
# Escala para peças em tela de 1080 px (novo): px
TIPO_PECA = {'display': 132, 'titulo': 96, 'grupo': 64, 'card': 48, 'apoio': 40, 'corpo': 34, 'interface': 28}
DUR = {'pressionar': 100, 'hover': 180, 'micro': 240, 'interface': 320, 'transicao': 560, 'revelar': 720}
CURVA = {'saida': [.22, 1, .36, 1], 'saida-longa': [.16, 1, .3, 1], 'entrada-saida': [.65, 0, .35, 1]}
C = {k: v[0] for k, v in CORES.items()}
CL = {k: v[1] for k, v in CORES.items()}


def grava(p, s):
    p = R / p; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding='utf-8')


def tokens():
    def css_cores(i): return '\n'.join(f'  --gfmx-{k}: {v[i]};' for k, v in CORES.items())
    base = [f'  --gfmx-espaco-{k}: {v}px;' for k, v in ESPACO.items()]
    base += ['  --gfmx-espaco-secao: clamp(6rem, 4rem + 8vw, 11rem);', '  --gfmx-container: 1120px;']
    base += [f'  --gfmx-raio-{k}: {v}px;' for k, v in RAIO.items()]
    base += ['  --gfmx-fonte: "Outfit", ui-sans-serif, system-ui, "Segoe UI", Roboto, sans-serif;']
    for k, (s, w, t, l) in TIPO.items():
        base += [f'  --gfmx-{k}-tamanho: {s};', f'  --gfmx-{k}-peso: {w};', f'  --gfmx-{k}-tracking: {t}em;', f'  --gfmx-{k}-entrelinha: {l};']
    base += [f'  --gfmx-tempo-{k}: {v}ms;' for k, v in DUR.items()]
    base += [f'  --gfmx-curva-{k}: cubic-bezier({", ".join(map(str, v))});' for k, v in CURVA.items()]
    grava('tokens/tokens.css', f'''/* Gerado por _fonte/gerar.py. Edite lá. */
@font-face {{
  font-family: "Outfit";
  src: url("../fontes/outfit-latin-wght-normal.woff2") format("woff2");
  font-weight: 100 900;
  font-display: swap;
}}
:root {{
{chr(10).join(base)}
}}
/* Tema escuro é o padrão da marca. */
:root, [data-tema="escuro"] {{
{css_cores(0)}
}}
[data-tema="claro"] {{
{css_cores(1)}
}}
''')
    num = lambda v, u: {'value': v, 'unit': u}
    for i, modo in enumerate(('escuro', 'claro')):
        grava(f'tokens/cores-{modo}.json', json.dumps({'cor': {'$type': 'color', **{k: {'$value': v[i], '$description': v[2]} for k, v in CORES.items()}}}, indent=2, ensure_ascii=False) + '\n')
    grava('tokens/base.json', json.dumps({
        'espaco': {'$type': 'dimension', **{k: {'$value': num(v, 'px')} for k, v in ESPACO.items()}},
        'raio': {'$type': 'dimension', **{k: {'$value': num(v, 'px')} for k, v in RAIO.items()}},
        'fonte': {'familia': {'$type': 'fontFamily', '$value': 'Outfit'}},
        'peso': {'$type': 'fontWeight', 'texto': {'$value': 400}, 'interface': {'$value': 500}, 'titulo': {'$value': 600}, 'display': {'$value': 700}},
        'peca-1080': {'$type': 'dimension', **{k: {'$value': num(v, 'px')} for k, v in TIPO_PECA.items()}},
        'tempo': {'$type': 'duration', **{k: {'$value': num(v, 'ms')} for k, v in DUR.items()}},
        'curva': {'$type': 'cubicBezier', **{k: {'$value': v} for k, v in CURVA.items()}},
    }, indent=2, ensure_ascii=False) + '\n')
    # Amostras Adobe (.ase); transparências ficam de fora, o formato não as guarda.
    blocos = b''; n = 0
    for i, modo in enumerate(('escuro', 'claro')):
        for k, v in CORES.items():
            if len(v[i]) != 7: continue
            nome = f'GFMX {modo} / {k}'
            rgb = [int(v[i][j:j + 2], 16) / 255 for j in (1, 3, 5)]
            d = struct.pack('>H', len(nome) + 1) + nome.encode('utf-16-be') + b'\0\0' + b'RGB ' + struct.pack('>3fH', *rgb, 0)
            blocos += struct.pack('>HI', 1, len(d)) + d; n += 1
    (R / 'tokens/gfmx-cores.ase').write_bytes(b'ASEF' + struct.pack('>HHI', 1, 0, n) + blocos)


# ───────────────────────── Texto ─────────────────────────
_f = {}
def fonte(w):
    if w not in _f:
        t = instantiateVariableFont(TTFont(FONTE), {'wght': w})
        p = Path(tempfile.gettempdir()) / f'gfmx-outfit-{os.getpid()}-{w}.ttf'; t.save(p)
        _f[w] = (t, hb.Font(hb.Face(p.read_bytes()))); p.unlink()
    return _f[w]

def molda(s, w):
    b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(fonte(w)[1], b)
    return b

def largura(s, tam, w=400, ls=0):
    return sum(p.x_advance for p in molda(s, w).glyph_positions) * tam / 1000 + ls * tam * len(s)

def contorno(s, x, y, tam, w, cor, ls=0):
    """Texto convertido em curvas (para a assinatura da marca)."""
    t = fonte(w)[0]; gs = t.getGlyphSet(); ordem = t.getGlyphOrder(); b = molda(s, w); k = tam / 1000; d = ''
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        pen = SVGPathPen(gs, lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
        gs[ordem[i.codepoint]].draw(TransformPen(pen, (k, 0, 0, -k, x + p.x_offset * k, y)))
        d += pen.getCommands(); x += p.x_advance * k + ls * tam
    return f'<path fill="{cor}" d="{d}"/>'

def T(s, x, y, tam, w=400, cor=C['osso'], ls=0, anc='start'):
    s = s.replace('&', '&amp;')
    e = f' letter-spacing="{ls * tam:.2f}"' if ls else ''
    a = f' text-anchor="{anc}"' if anc != 'start' else ''
    return f'<text x="{x:g}" y="{y:g}" font-family="Outfit" font-size="{tam:g}" font-weight="{w}" fill="{cor}"{e}{a}>{s}</text>'

def bloco(linhas, x, y, tam, w, ls, lh, anc='start'):
    """linhas: [(texto, cor)]; y = topo das maiúsculas da primeira linha. Devolve (svg, base da última linha)."""
    b = y + tam * .7
    return ''.join(T(s, x, b + i * tam * lh, tam, w, c, ls, anc) for i, (s, c) in enumerate(linhas)), b + (len(linhas) - 1) * tam * lh

def cabe(linhas, tam, w, ls, maxw):
    return min([tam] + [int(tam * maxw / largura(s, tam, w, ls)) for s, _ in linhas])

# ───────────────────────── Marca e ícones ─────────────────────────
LETRAS = {
    'g': ('<circle cx="32" cy="28" r="20"/><path d="M52 28V44Q52 64 30 64H10"/>', 16),
    'f': ('<path d="M26 64V24Q26 8 46 8H58M8 36H50"/>', 16),
    'm': ('<path d="M8 64V30A14 14 0 0 1 36 30V64M36 30A14 14 0 0 1 64 30V64"/>', 16),
    'x': ('<path d="M10 10L62 62M62 10L10 62"/>', 18),
}
POS = {'g': (14, 14), 'f': (114, 14), 'm': (14, 114), 'x': (114, 114)}

def letra(l, x, y, tam, cor):
    d, s = LETRAS[l]
    return f'<g transform="translate({x:g} {y:g}) scale({tam / 72:.5g})" fill="none" stroke="{cor}" stroke-width="{s}">{d}</g>'

def emblema(x, y, tam, cor=C['osso'], fundo=None):
    r = f'<rect width="200" height="200" fill="{fundo}"/>' if fundo else ''
    return f'<g transform="translate({x:g} {y:g}) scale({tam / 200:.5g})">{r}' + ''.join(letra(l, *POS[l], 72, cor) for l in LETRAS) + '</g>'

UI = {  # caixa 16, traço 1.5 — site, salvo indicação
    'seta-direita': 'M3 8h10M9 4l4 4-4 4', 'seta-cima': 'M8 13V3M4 7l4-4 4 4', 'seta-externa': 'M4 12l8-8M4 4h8v8',
    'check': 'M3.5 8l3 3 6-6',
    # novos
    'seta-baixo': 'M8 3v10M4 9l4 4 4-4', 'seta-esquerda': 'M13 8H3M7 4L3 8l4 4', 'fechar': 'M4 4l8 8M12 4l-8 8',
    'mais': 'M8 3v10M3 8h10', 'alerta': 'M8 2.5v7M8 11.5v2',
}
SERVICO = {  # caixa 48, traço 3.5 — site, salvo indicação
    'sites': 'M5 7h38v34H5zM5 17h38', 'paineis': 'M5 5h14v14H5zM29 5h14v14H29zM5 29h14v14H5zM29 29h14v14H29z',
    'sistemas': 'M6 19h10v10H6zM32 6h10v10H32zM32 32h10v10H32zM16 24h8V11h8M24 24v13h8',
    'sem-peso': 'M23 8H8v32h32V25M22 26 40 8M26 8h14v14',
    # novos
    'cobranca': 'M8 5h32v38H8zM16 16h16M16 24h16M16 32h8', 'agenda': 'M5 10h38v33H5zM5 20h38M15 4v11M33 4v11',
    'conversa': 'M5 7h38v26H22L12 42V33H5z', 'resultado': 'M43 24A19 19 0 1 1 24 5M15 22l9 9L43 10',
    'processo': 'M5 18h12v12H5zM31 18h12v12H31zM17 24h14', 'tempo': 'M24 5A19 19 0 0 1 24 43A19 19 0 0 1 24 5M24 13v12h9',
}
NOVOS = {'seta-baixo', 'seta-esquerda', 'fechar', 'mais', 'alerta', 'cobranca', 'agenda', 'conversa', 'resultado', 'processo', 'tempo'}

def icone(n, x, y, tam, cor):
    d, cx, s = (UI[n], 16, 1.5) if n in UI else (SERVICO[n], 48, 3.5)
    return f'<path transform="translate({x:g} {y:g}) scale({tam / cx:.5g})" fill="none" stroke="{cor}" stroke-width="{s}" d="{d}"/>'

def svg(w, h, corpo, fundo=None):
    r = f'<rect width="{w:g}" height="{h:g}" fill="{fundo}"/>' if fundo else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}">{r}{corpo}</svg>\n'

# ───────────────────────── Componentes em SVG (k = fator de escala) ─────────────────────────
def botao(rot, x, y, k=2, ic='seta-direita', var='primario', tam='md', tema=C):
    """Devolve (svg, largura, altura). Medidas do site: 52/44 de altura, 24/16 de padding, 12 de gap, texto 14, ícone 16."""
    h, pad = ((52, 24) if tam == 'md' else (44, 16)); fs = 14 * k
    tw = largura(rot, fs, 500); w = 2 * pad * k + tw + (28 * k if ic else 0); h *= k
    prim = var == 'primario'; cor = tema['void'] if prim else tema['osso']
    sw = 0 if prim else k
    borda = '' if prim else f' stroke="{tema["osso"]}" stroke-opacity="{.16 if tema is C else .3}" stroke-width="{k}"'
    s = f'<rect x="{x + sw / 2:g}" y="{y + sw / 2:g}" width="{w - sw:.1f}" height="{h - sw:g}" rx="{(h - sw) / 2:g}" fill="{tema["osso"] if prim else "none"}"{borda}/>'
    s += T(rot, x + pad * k, y + h / 2 + fs * .34, fs, 500, cor)
    if ic: s += icone(ic, x + pad * k + tw + 12 * k, y + h / 2 - 8 * k, 16 * k, cor)
    return s, w, h

def chip(rot, x, y, k=2, tipo='papel'):
    fs = 13 * k; cat = tipo == 'categoria'; h = (28 if cat else 26) * k; pad = (12 if cat else 9.6) * k
    w = largura(rot, fs, 600 if cat else 400); ponto = tipo in ('disponivel', 'andamento'); W = w + 2 * pad + (14 * k if ponto else 0)
    cor = {'categoria': C['osso'], 'disponivel': C['disponivel']}.get(tipo, C['cinza'])
    s = f'<rect x="{x + k / 2:g}" y="{y + k / 2:g}" width="{W - k:.1f}" height="{h - k:g}" rx="{(h - k) / 2:g}" fill="{C["superficie-2"] if cat else "none"}" stroke="{C["osso"]}" stroke-opacity=".08" stroke-width="{k}"/>'
    if ponto:
        s += f'<circle cx="{x + pad + 3 * k:g}" cy="{y + h / 2:g}" r="{(3 if tipo == "disponivel" else 2.25) * k:g}" ' + (f'fill="{cor}"/>' if tipo == 'disponivel' else f'fill="none" stroke="{cor}" stroke-width="{1.5 * k}"/>')
    return s + T(rot, x + pad + (14 * k if ponto else 0), y + h / 2 + fs * .34, fs, 600 if cat else 400, cor), W, h

def caixa(x, y, w, h, r, fundo, op=.08, sw=2):
    b = f' stroke="{C["osso"]}" stroke-opacity="{op}" stroke-width="{sw}"' if op else ''
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fundo}"{b}/>'

def rodape(w, y, x=80, cor=C['osso'], cor2=C['cinza'], tam=28):
    return T('GFMX Labs', x, y, tam, 500, cor) + T('gfmx.dev', w - x, y, tam, 400, cor2, 0, 'end')

O, Z = C['osso'], C['cinza']

def demo_cobranca(x, y, w, k=2):
    h = 236 * k; s = caixa(x, y, w, h, 16 * k, C['campo'], .08, k); p = 24 * k
    s += T('XPay me', x + p, y + 38 * k, 14 * k, 500) + T('Concluído', x + w - p, y + 38 * k, 13 * k, 400, Z, 0, 'end')
    for i, t in enumerate(('Cobrança emitida', 'Lembrete enviado', 'Pagamento confirmado')):
        cy = y + (84 + i * 54) * k
        s += f'<circle cx="{x + p + 13 * k:g}" cy="{cy:g}" r="{12.5 * k:g}" fill="none" stroke="{O}" stroke-opacity=".16" stroke-width="{k}"/>'
        s += icone('check', x + p + 5 * k, cy - 8 * k, 16 * k, C['sinal'] if i == 2 else O) + T(t, x + p + 38 * k, cy + 5.5 * k, 16 * k)
        if i < 2: s += f'<path d="M{x + p:g} {cy + 27 * k:g}H{x + w - p:g}" stroke="{O}" stroke-opacity=".08" stroke-width="{k}"/>'
    return s, h

# ───────────────────────── Modelos ─────────────────────────
def modelos():
    M = {}; W, H = 1080, 1350; m = 80; U = W - 2 * m
    def titulo(l, y, tam, x=m, maxw=U, w=700, ls=-.045, lh=.98):
        t = cabe(l, tam, w, ls, maxw); return bloco(l, x, y, t, w, ls, lh)

    l = [('Não compre', Z), ('mais uma', Z), ('ferramenta.', Z), ('Contrate o', O), ('resultado.', O)]
    a, b = titulo(l, 330, 168)
    M['feed-01-tese'] = (W, H, emblema(m - 7, m - 7, 104) + a + rodape(W, H - m), C['void'])

    s = emblema(m - 7, m - 7, 104)
    a, b = titulo([('Duas formas de', O), ('contratar software.', O)], 262, 112); s += a
    s += caixa(m, 550, U, 270, 40, C['superficie']) + chip('SaaS', m + 48, 590, 2, 'categoria')[0]
    s += T('Você opera.', m + 48, 716, 64, 600, O, -.025) + T('A ferramenta pronta para a sua equipe usar.', m + 48, 770, 32, 400, Z)
    s += f'<rect x="{m}" y="850" width="{U}" height="320" rx="40" fill="{O}"/>'
    s += f'<rect x="{m + 48}" y="890" width="{largura("OaaS", 26, 600) + 48:.1f}" height="56" rx="28" fill="{C["void"]}"/>' + T('OaaS', m + 72, 927, 26, 600, O)
    s += T('Opera por você.', m + 48, 1024, 72, 600, C['void'], -.025) + T('O software executa o processo por completo', m + 48, 1084, 32, 400, C['destaque-texto']) + T('e entrega o resultado.', m + 48, 1126, 32, 400, C['destaque-texto'])
    M['feed-02-comparativo'] = (W, H, s + rodape(W, H - m), C['void'])

    s = caixa(m, m, U, H - 2 * m - 76, 40, C['superficie']); d, dh = demo_cobranca(m + 32, m + 32, U - 64, 2.4); s += d
    y = m + 32 + dh + 44; c1, w1, _ = chip('Cobrador', m + 48, y); s += c1 + chip('Em desenvolvimento', m + 48 + w1 + 20, y, 2, 'andamento')[0]
    a, b = titulo([('Cobrança executada', O), ('de ponta a ponta.', O)], y + 104, 88, m + 48, U - 96, 600, -.03, 1.06); s += a
    for i, t in enumerate(('O XPay me emite, lembra o cliente e acompanha', 'cada pagamento até a confirmação.')): s += T(t, m + 48, b + 74 + i * 48, 34, 400, Z)
    M['feed-03-produto'] = (W, H, s + rodape(W, H - m), C['void'])

    s = emblema(m - 7, m - 7, 104, C['void'])
    a, b = titulo([('O software', C['destaque-cinza']), ('faz o trabalho.', C['destaque-cinza']), ('Você fica com', C['void']), ('o resultado.', C['void'])], 330, 150)
    M['feed-04-claro'] = (W, H, s + a + rodape(W, H - m, m, C['void'], C['destaque-texto']), O)

    s = letra('x', 250, 380, 1180, '#1f1f1f')
    a, b = titulo([('Sem ruído.', O)], m, 168); s += a
    M['feed-05-geometria'] = (W, H, s + T('Sites, painéis e sistemas sob medida.', m, b + 84, 40, 400, Z) + rodape(W, H - m), C['carbono'])

    s = emblema(m - 7, m - 7, 104); a, b = titulo([('Qual resultado', O), ('você quer', O), ('contratar?', O)], 330, 150); s += a
    for i, t in enumerate(('Conte qual processo toma tempo da sua equipe', 'hoje. A conversa inicial é sem custo.')): s += T(t, m, b + 100 + i * 58, 40, 400, Z)
    s += f'<path d="M{m} {H - 230}H{W - m}" stroke="{O}" stroke-opacity=".16" stroke-width="2"/>' + T('gfmx.dev', m, H - 112, 80, 600, O, -.025) + icone('seta-externa', W - m - 72, H - 172, 72, O)
    M['feed-06-contato'] = (W, H, s, C['void'])

    h = 1920; s = emblema(m - 7, 270, 120)
    a, b = titulo([('Tire o trabalho', Z), ('da rotina.', Z), ('Fique com', O), ('o resultado.', O)], 640, 190); s += a
    s += T('O software executa.', m, b + 100, 44, 400, Z) + T('Você acompanha.', m, b + 162, 44, 400, Z)
    M['story-01-chamada'] = (W, h, s, C['void'])

    w, h = 1200, 630; s = emblema(58, 58, 84)
    a, b = titulo([('Não compre mais uma ferramenta.', Z), ('Contrate o resultado.', O)], 236, 92, 64, w - 128); s += a
    s += botao('Iniciar um projeto', 64, h - 64 - 78, 1.5)[0] + T('gfmx.dev', w - 64, h - 92, 24, 400, Z, 0, 'end')
    M['anuncio-01-horizontal'] = (w, h, s, C['void'])

    w, h = 1920, 1080; s = emblema(112, 112, 120)
    a, b = titulo([('Título da apresentação', Z), ('termina no resultado.', O)], 430, 156, 120, w - 240); s += a
    s += T('Frase de apoio, em uma linha.', 120, b + 96, 40, 400, Z) + rodape(w, h - 112, 120)
    M['slide-01-capa'] = (w, h, s, C['void'])

    ex = 120 + (w - 240 + 36) * 3 / 12  # eixo da coluna 4
    s = emblema(112, 112, 88); a, b = titulo([('Uma ideia por slide.', O)], 122, 84, ex, w - ex - 120, 600, -.03); s += a
    s += T('Título e apoio começam na coluna 4. O vazio à esquerda é intencional.', ex, b + 72, 34, 400, Z)
    cw = (w - 240 - 60) / 3
    for i, (ic, t, d1, d2) in enumerate((('sites', 'Sites', 'Leves, precisos e feitos', 'para converter.'), ('paineis', 'Painéis', 'Toda a operação', 'em uma única tela.'), ('sistemas', 'Sistemas', 'Moldados ao seu', 'fluxo real.'))):
        x = 120 + i * (cw + 30); s += caixa(x, 400, cw, 480, 30, C['superficie'], .08, 1.5) + icone(ic, x + 44, 444, 80, O)
        s += T(t, x + 48, 738, 48, 600, O, -.02) + T(d1, x + 48, 792, 30, 400, Z) + T(d2, x + 48, 834, 30, 400, Z)
    M['slide-02-conteudo'] = (w, h, s + rodape(w, h - 88, 120, O, Z, 26), C['void'])
    return M

# ───────────────────────── Saída ─────────────────────────
def png(itens):
    """itens: [(svg relativo, png relativo, escala)] — renderiza com a Outfit do pacote."""
    for a, b, k in itens:
        s = (R / a).read_text(); w, h = [float(s.split(f'{t}="')[1].split('"')[0]) for t in ('width', 'height')]
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
            f.write(f'<meta charset=utf-8><style>@font-face{{font-family:Outfit;font-weight:100 900;src:url("{FONTE.as_uri()}")}}html,body{{margin:0;background:transparent;overflow:hidden}}svg{{display:block}}</style>{s}')
        (R / b).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([CHROME, '--headless', '--no-sandbox', '--allow-file-access-from-files', '--hide-scrollbars', '--default-background-color=00000000', f'--force-device-scale-factor={k}',
                        f'--window-size={-(-w // 1):.0f},{-(-h // 1):.0f}', '--virtual-time-budget=2000', f'--screenshot={R / b}', f'file://{f.name}'], check=True, capture_output=True)
        os.unlink(f.name)

def main():
    tokens(); fila = []
    # Logo
    preto = C['void']
    for n, cor, fundo in (('emblema-escuro', O, preto), ('emblema-claro', preto, '#ffffff'), ('emblema-osso-transparente', O, None), ('emblema-preto-transparente', preto, None)):
        grava(f'logo/svg/{n}.svg', svg(200, 200, emblema(0, 0, 200, cor, fundo))); fila.append((f'logo/svg/{n}.svg', f'logo/png/{n}-1024.png', 5.12))
    for n, cor in (('assinatura-osso', O), ('assinatura-preto', preto)):
        tw = largura('GFMX Labs', 104, 500, -.02)
        grava(f'logo/svg/{n}.svg', svg(round(228 + tw + 14), 200, emblema(0, 0, 200, cor) + contorno('GFMX Labs', 228, 100 + 104 * .338, 104, 500, cor, -.02)))
        fila.append((f'logo/svg/{n}.svg', f'logo/png/{n}.png', 4))
    for l in LETRAS: grava(f'logo/letras/{l}.svg', svg(72, 72, letra(l, 0, 0, 72, 'currentColor')))
    # Ícones
    for n, d in UI.items(): grava(f'icones/interface/{n}.svg', svg(16, 16, icone(n, 0, 0, 16, 'currentColor')))
    for n, d in SERVICO.items(): grava(f'icones/servicos/{n}.svg', svg(48, 48, icone(n, 0, 0, 48, 'currentColor')))
    # Componentes
    P = {'botao-primario': botao('Iniciar um projeto', 0, 0), 'botao-secundario': botao('Ver como trabalhamos', 0, 0, ic=None, var='secundario'),
         'botao-externo': botao('Chamar no WhatsApp', 0, 0, ic='seta-externa'), 'botao-pequeno': botao('Falar com a gente', 0, 0, tam='sm'),
         'botao-primario-fundo-claro': botao('Iniciar um projeto', 0, 0, tema=CL), 'botao-secundario-fundo-claro': botao('Ver como trabalhamos', 0, 0, ic=None, var='secundario', tema=CL),
         'chip-oaas': chip('OaaS', 0, 0, tipo='categoria'), 'chip-saas': chip('SaaS', 0, 0, tipo='categoria'), 'chip-papel': chip('Cobrador', 0, 0),
         'chip-disponivel': chip('Disponível', 0, 0, tipo='disponivel'), 'chip-em-desenvolvimento': chip('Em desenvolvimento', 0, 0, tipo='andamento')}
    for n, (s, w, h) in P.items():
        grava(f'componentes/svg/{n}.svg', svg(-(-w // 1), h, s)); fila.append((f'componentes/svg/{n}.svg', f'componentes/png/{n}.png', 2))
    # Modelos
    for n, (w, h, s, f) in modelos().items():
        grava(f'modelos/svg/{n}.svg', svg(w, h, s, f)); fila.append((f'modelos/svg/{n}.svg', f'modelos/png/{n}.png', 1))
    png(fila); print(len(fila), 'PNGs gerados')

if __name__ == '__main__': main()
