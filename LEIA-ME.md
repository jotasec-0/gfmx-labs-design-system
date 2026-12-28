# Design system da GFMX Labs

Pacote para o marketing criar peças com a mesma identidade do site.

**Comece por `index.html`** (abra no navegador) ou por `guia.pdf`.

| Pasta | O que tem | Para quê |
|---|---|---|
| `fontes/` | Outfit variável (.ttf), versão web (.woff2) e licença | Instale o .ttf antes de abrir os SVGs |
| `logo/` | Emblema, assinatura e letras, em SVG e PNG | Toda peça |
| `icones/` | 9 ícones de interface e 10 de serviço, em SVG | Posts, slides, site |
| `componentes/` | Botões e chips em SVG e PNG transparente; todos os componentes em CSS | Montar peças e páginas |
| `modelos/` | 10 modelos editáveis (SVG) e suas prévias (PNG) | Feed, story, anúncio e slides |
| `tokens/` | Cores, espaços, raios e tipografia em CSS, JSON e .ase | Figma, Adobe e código |
| `tom-de-voz.md` | Como a marca escreve | Todo texto |

## Como usar

- **Figma:** instale a Outfit e arraste o SVG do modelo para a tela. O texto entra editável. Os JSON de `tokens/` seguem o formato DTCG, lido por plugins como o Tokens Studio.
- **Illustrator e Photoshop:** importe `tokens/gfmx-cores.ase` no painel Amostras. Ao redimensionar logo ou ícones no Illustrator, ligue "Dimensionar traçados e efeitos".
- **Canva:** use a fonte Outfit e os PNGs de `logo/` e `componentes/`. Refaça o texto sobre a prévia do modelo.

## O que veio do site e o que é novo

Vieram do código atual do site: cores dos dois temas, tipografia, raios, botões, chips, cards, campos, 4 ícones de interface e 4 de serviço.

Foram criados aqui e precisam da sua aprovação: assinatura horizontal, área de proteção e tamanhos mínimos da logo, escala de espaços nomeada, escala tipográfica para peças, letra ampliada como recurso gráfico, cor `destaque-cinza`, 5 ícones de interface, 6 de serviço, tom por canal e todos os modelos.

## Atenção

- Os carrosséis em `output/carrossel-gfmx*` usam a identidade anterior (Archivo, Plex Mono e linhas de grade). Não os use como referência.
- Este pacote segue o código do site. Onde ele difere de `rebrandign - start/guides/02-design-system.md`, vale o site. Exemplos: "Disponível" é verde, o texto do botão tem 14 px e o hover do primário escurece.
- As cores são RGB. Para impressão, faça prova com a gráfica, principalmente do laranja, que perde brilho em CMYK.

## Regerar os arquivos

Edite `_fonte/gerar.py` e siga as instruções no topo do arquivo. `componentes/componentes.css`, `index.html`, `guia.pdf` e os textos são mantidos à mão.
