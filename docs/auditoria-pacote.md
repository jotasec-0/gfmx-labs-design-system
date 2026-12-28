# Auditoria do pacote `gfmx-design-system.zip`

Relatório técnico da verificação realizada sobre os 91 arquivos originais extraídos do `.zip` para este repositório. Nenhum ativo visual original foi alterado; as inconsistências abaixo estão documentadas para decisão antes da versão 1.1.

## 1. Inventário verificado

| Pasta | Arquivos | Formato | Situação |
|---|---:|---|---|
| `/` (raiz original) | 4 | `LEIA-ME.md`, `tom-de-voz.md`, `index.html`, `guia.pdf` (14 páginas) | Íntegro |
| `_fonte/` | 1 | `gerar.py` (343 linhas) | Íntegro |
| `tokens/` | 5 | `tokens.css`, `base.json`, `cores-escuro.json`, `cores-claro.json`, `gfmx-cores.ase` (2.076 bytes, assinatura `ASEF`) | Íntegro |
| `fontes/` | 3 | `Outfit-Variavel.ttf`, `outfit-latin-wght-normal.woff2`, `OFL.txt` | Íntegro |
| `logo/svg/` | 6 | 4 emblemas + 2 assinaturas horizontais (wordmark em curvas) | Íntegro |
| `logo/png/` | 6 | 4 emblemas `1024 px` + 2 assinaturas | Íntegro |
| `logo/letras/` | 4 | `g.svg`, `f.svg`, `m.svg`, `x.svg` (`72×72`, `currentColor`) | Íntegro |
| `icones/interface/` | 9 | SVGs `16×16`, traço `1,5` (`currentColor`) | Íntegro |
| `icones/servicos/` | 10 | SVGs `48×48`, traço `3,5` (`currentColor`) | Íntegro |
| `componentes/` | 1 | `componentes.css` (64 linhas) | Íntegro |
| `componentes/svg/` | 11 | 6 botões + 5 chips | Íntegro |
| `componentes/png/` | 11 | Exportações transparentes correspondentes | Íntegro |
| `modelos/svg/` | 10 | Feed (`6`), story (`1`), anúncio (`1`), slides (`2`) com texto editável | Íntegro |
| `modelos/png/` | 10 | Prévias renderizadas com Outfit | Íntegro |
| **Total do `.zip`** | **91** | **50 SVGs válidos (XML + `viewBox`)** | **100% copiado** |

## 2. Paridade de tokens

- **Exata entre `_fonte/gerar.py`, `tokens/tokens.css` e `tokens/*.json`:**
  - 16 cores (escuro e claro), incluindo `linha` e `linha-forte` (omitidas intencionalmente em `gfmx-cores.ase`, que não armazena canal alfa).
  - 12 espaços nomeados (`1` a `44`).
  - 6 raios (`sm`, `md`, `lg`, `xl`, `2xl`, `pilula`).
  - 6 durações (`pressionar`, `hover`, `micro`, `interface`, `transicao`, `revelar`).
  - 3 curvas cubic-bezier (`saida`, `saida-longa`, `entrada-saida`).
- **Apenas em `tokens/tokens.css` (ausentes em `tokens/base.json`):**
  - `--gfmx-espaco-secao`, `--gfmx-container`, pilha completa de fallback de `--gfmx-fonte` e as 9 escalas tipográficas fluidas (36 variáveis CSS).
- **Apenas em `tokens/base.json` (ausentes em `tokens/tokens.css`):**
  - Grupo `peca-1080` e grupo `peso`.
- **Nomenclatura divergente:** nível 2 é `secao` em CSS/`index.html` e `titulo` em `base.json`/`TIPO_PECA`.
- **Observação DTCG:** `tokens/base.json` usa valores em objeto (`{"value": 4, "unit": "px"}`); confirme compatibilidade com a versão do plugin de importação (como Tokens Studio) usada pela equipe.

## 3. Contraste WCAG calculado

| Tema | Par | Razão calculada | Uso |
|---|---|---:|---|
| Escuro | `osso` (`#ececec`) / `void` (`#0a0a0a`) | 16,76:1 | Qualquer texto |
| Escuro | `cinza` (`#8a8a8a`) / `void` (`#0a0a0a`) | 5,73:1 | Qualquer texto |
| Escuro | `cinza` (`#8a8a8a`) / `superficie` (`#161616`) | 5,24:1 | Qualquer texto |
| Escuro | `sinal` (`#ff4f00`) / `void` (`#0a0a0a`) | 6,01:1 | Erro e check final |
| Escuro | `disponivel` (`#61db9b`) / `void` (`#0a0a0a`) | 11,42:1 | Chip Disponível |
| Destaque | `destaque-texto` (`#3a3a3a`) / `destaque-superficie` (`#ececec`) | 9,63:1 | Qualquer texto |
| Destaque | `destaque-cinza` (`#6b6b6b`) / `destaque-superficie` (`#ececec`) | 4,51:1 | Apenas títulos |
| Proibido | `sinal` (`#ff4f00`) / `osso` (`#ececec`) | 2,79:1 | Proibido |
| Claro | `osso` (`#171717`) / `void` (`#ffffff`) | 17,93:1 | Qualquer texto |
| Claro | `cinza` (`#565656`) / `void` (`#ffffff`) | 7,34:1 | Qualquer texto |
| Claro | `sinal` (`#a83b13`) / `void` (`#ffffff`) | 6,36:1 | Erro e check final |
| Claro | `disponivel` (`#126b43`) / `void` (`#ffffff`) | 6,54:1 | Chip Disponível |

## 4. Conformidade de texto e regras nos 10 modelos

- **Palavras da coluna "Evite", exclamações, emojis e hashtags:** nenhuma ocorrência nos 10 SVGs.
- **Grafia de `OaaS` e `SaaS`:** correta em todos os modelos (nunca em caixa-alta).
- **Acento `sinal` (`#ff4f00`):** exatamente 1 ponto no total (`feed-03-produto.svg`, check final de "Pagamento confirmado"), dentro do limite de até 2 pontos por peça e nunca sobre `osso`.
- **Áreas seguras em `story-01-chamada.svg`:** topo livre (~278 px vs. mínimo 250 px) e base livre (~576 px vs. mínimo 340 px).
- **Fontes legadas (`Archivo`, `Plex Mono`, `IBM Plex`):** nenhuma ocorrência em `tokens/`, `componentes/`, `logo/svg/`, `icones/` ou `modelos/svg/`.

## 5. Pontos sutis para revisão na próxima versão

1. **Cor fora dos tokens em `modelos/svg/feed-05-geometria.svg`:** a letra `x` ampliada sobre `carbono` (`#141414`) usa `#1f1f1f`, que não está declarado em `CORES`, `tokens.css` nem JSON. Decidir entre formalizar o token ou usar `grafite` (`#262626`).
2. **Valores fora dos tokens em `componentes/componentes.css`:** `.gfmx-aviso` usa `border-radius: 14px` (entre `md: 12px` e `lg: 16px`); chips e campos usam `13px` (`.8125rem`) sem token nomeado; `--gfmx-curva-*` e 4 durações não são consumidas em `componentes.css`.
3. **Variações de escala nos modelos:**
   - `modelos/svg/feed-03-produto.svg` usa `k=2,4` na demonstração (acima do Fator 2 documentado) e omite o emblema.
   - `modelos/svg/feed-05-geometria.svg` omite o emblema (apenas rodapé textual).
   - `modelos/svg/anuncio-01-horizontal.svg` (`1200×630`) usa `k=1,5`, deixando o texto do botão em `21 px` e `gfmx.dev` em `24 px`. Confirmar que a exceção se aplica a formatos `1200×630` (o piso de `26 px` foi definido para artes de `1080 px`).
   - `modelos/svg/feed-02-comparativo.svg` desenha o chip `OaaS` sem reutilizar `chip()` (deslocamento visual de `1 px` em relação ao chip `SaaS`) e usa `OaaS` sem forma extensa na arte — confirmar se a legenda atende à regra de primeira menção.
   - `modelos/svg/feed-03-produto.svg` traz `"Concluído"` e `"Pagamento confirmado"` na interface ilustrativa e usa `"o cliente"`. Manter sempre o chip **Em desenvolvimento** visível ao publicar.
   - `modelos/svg/slide-02-conteudo.svg` usa calha de `36 px` em `1920 px` (`gerar.py`, linha 245) e espaço de `30 px` entre cards, diferentes da grade web (`24 px` em `1120 px`).
4. **Logo em fundo claro:** `emblema-claro.svg`, `emblema-preto-transparente.svg` e `assinatura-preto.svg` usam `#0a0a0a`, enquanto o token `osso` do tema claro é `#171717`. Também há diferença sutil em `destaque-superficie` (`#ececec` escuro vs. `#ededed` claro).
5. **Pequenos ajustes editoriais em `index.html` e `LEIA-ME.md`:**
   - Tabela tipográfica omite `pequeno` (`15 px`); grade de cores exibe 14 dos 16 tokens (`linha` e `linha-forte` ficam só em texto); tabela de contraste não inclui os pares do tema claro; não há seção visual para tokens de movimento.
   - `icones/interface/seta-baixo.svg` está rotulado como `"Baixar *"` em `index.html`, embora o desenho seja uma seta simples para baixo.
   - Link `"Aviso de Privacidade"` em `index.html` aponta provisoriamente para `#componentes`.
   - Conferir a grafia do caminho legado citado em `LEIA-ME.md` (`rebrandign - start/guides/02-design-system.md`).
6. **Sub-pixel em `componentes/svg/`:** `_fonte/gerar.py` arredonda a largura do `viewBox` com `ceil()` enquanto os `<rect>` usam uma casa decimal (`0,1–0,9 px` de folga à direita; em `chip-disponivel.svg` o traço encosta no limite `x=185`).

## 6. Itens novos pendentes de aprovação

Os itens criados no pacote original além do código do site (assinatura horizontal, área de proteção/tamanhos mínimos, escala de espaços nomeada, escala tipográfica para peças, letra ampliada, `destaque-cinza`, 5 ícones de interface, 6 ícones de serviço, tom por canal e 10 modelos) estão consolidados em `docs/governanca-e-aprovacoes.md`.
