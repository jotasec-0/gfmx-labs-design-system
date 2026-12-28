# Guia de marketing da GFMX Labs

Guia operacional para produzir peças de feed, stories, anúncios, slides e textos usando exclusivamente os ativos, tokens e regras deste repositório.

## 1. Preparação por ferramenta

- **Figma:** instale `fontes/Outfit-Variavel.ttf` antes de abrir os arquivos. Arraste o SVG desejado de `modelos/svg/` para a tela para manter o texto editável. Os JSONs de `tokens/` (`base.json`, `cores-escuro.json`, `cores-claro.json`) seguem o formato DTCG, compatível com plugins como Tokens Studio.
- **Illustrator e Photoshop:** importe `tokens/gfmx-cores.ase` no painel Amostras. Ao redimensionar logo ou ícones no Illustrator, ative "Dimensionar traçados e efeitos".
- **Canva:** use a fonte `Outfit` e os PNGs transparentes de `logo/png/` e `componentes/png/`. Refaça os textos sobre a prévia de `modelos/png/`.

Não use os carrosséis legados em `output/carrossel-gfmx*` nem versões divergentes de `rebrandign - start/guides/02-design-system.md`.

## 2. Formatos e áreas seguras

| Formato | Dimensão | Margem e áreas seguras | Observações de composição |
|---|---|---|---|
| Feed (vertical) | `1080 × 1350 px` | Margem de `80 px` nas quatro bordas (área útil `920 px`) | Sem botão desenhado; feche com `gfmx.dev` e `GFMX Labs`. |
| Story | `1080 × 1920 px` | Margem lateral `80 px`; topo livre de `250 px`; base livre de `340 px` | Mantenha emblema, textos e elementos críticos fora das zonas cobertas pela interface do aplicativo. |
| Anúncio horizontal | `1200 × 630 px` | Margem de `64 px` nas bordas (referência `anuncio-01-horizontal`) | Peça clicável: aceita um botão primário (escala `1,5`, altura `78 px`) e `gfmx.dev` à direita. |
| Slides (apresentação) | `1920 × 1080 px` | Margem lateral `120 px`; eixo de título na **coluna 4** nos slides de conteúdo | Em capa, título em destaque ocupa a largura útil; em conteúdo, título e apoio começam na coluna 4, com vazio intencional à esquerda, e cards ocupam a largura total. |

## 3. Escala tipográfica (site vs peça de 1080 px)

A fonte única é `Outfit`. Quanto maior o texto, mais fechado o espaço entre letras.

| Estilo | Site (celular a desktop) | Peça de 1080 px | Peso | Entre letras | Entrelinha |
|---|---|---|---|---|---|
| Display | `40 a 104 px` | `132 px` (até `190 px` quando o título ocupa a peça) | `700` | `-4,5%` (`-0.045em`) | `0,96` |
| Seção | `32 a 56 px` | `96 px` | `600` | `-3%` (`-0.03em`) | `1,04` |
| Grupo | `28 a 40 px` | `64 px` | `600` | `-2,5%` (`-0.025em`) | `1,1` |
| Card | `22 a 28 px` | `48 px` | `600` | `-2%` (`-0.02em`) | `1,15` |
| Apoio | `18 a 22 px` | `40 px` | `400` | `0` | `1,5` |
| Corpo | `17 px` | `34 px` | `400` | `0` | `1,6` |
| Interface | `14 px` | `28 px` | `500` | `0` | `1,43` |
| Rótulo | `12 px` | Não usar | `500` | `+14%` (`0.14em`) | `1,2` |

**Regra de leitura:** nenhum texto pode ficar abaixo de `26 px` em uma arte de `1080 px`.

## 4. Tabela de conversão Fator 2

Para levar um componente do site para uma tela de `1080 px`, multiplique as dimensões por `2`.

| Item | Site (1×) | Peça de 1080 px (2×) |
|---|---|---|
| Botão padrão — altura | `52 px` | `104 px` |
| Botão padrão — preenchimento lateral | `24 px` | `48 px` |
| Botão padrão — texto | `14 px` (peso `500`) | `28 px` (peso `500`) |
| Botão padrão — ícone | `16 px` | `32 px` |
| Botão padrão — espaço texto/ícone | `12 px` | `24 px` |
| Botão pequeno — altura | `44 px` | `88 px` |
| Botão pequeno — preenchimento lateral | `16 px` | `32 px` |
| Chip categoria — altura / lateral | `28 px` / `12 px` | `56 px` / `24 px` |
| Chip papel e status — altura / lateral | `26 px` / `9,6 px` | `52 px` / `19,2 px` |
| Chip — texto | `13 px` | `26 px` |
| Chip de status — diâmetro do ponto | `6 px` | `12 px` |
| Raio `sm` (quadros pequenos) | `8 px` | `16 px` |
| Raio `md` (campos) | `12 px` | `24 px` |
| Raio `lg` (palco de demonstração) | `16 px` | `32 px` |
| Raio `xl` (cards e tiles) | `20 px` | `40 px` |
| Raio `2xl` (menu mobile) | `24 px` | `48 px` |
| Raio `pilula` (botões e chips) | `999 px` | `999 px` (ou metade da altura) |

Exceção documentada: no modelo `anuncio-01-horizontal` (`1200 × 630 px`), o botão usa fator `1,5` (altura `78 px`).

## 5. Catálogo dos 10 modelos editáveis

Todos os modelos estão em `modelos/svg/<nome>.svg` (editável) e `modelos/png/<nome>.png` (prévia).

| Arquivo | Dimensão | Uso recomendado | Estrutura principal |
|---|---|---|---|
| `feed-01-tese` | `1080 × 1350` | Abertura ou tese da marca | Só tipografia com Regra do Resultado, emblema no topo e rodapé `GFMX Labs` / `gfmx.dev`. |
| `feed-02-comparativo` | `1080 × 1350` | Comparação `SaaS` vs `OaaS` | Dois cards empilhados; o primeiro em `superficie`, o segundo em destaque `osso`. |
| `feed-03-produto` | `1080 × 1350` | Produto em ação | Palco de demonstração (`XPay me`), chips de papel e status obrigatórios, título e resumo. |
| `feed-04-claro` | `1080 × 1350` | Variação visual no feed | Fundo `osso`, emblema preto e título com `destaque-cinza` e `void`. |
| `feed-05-geometria` | `1080 × 1350` | Frase curta e respiro | Fundo `carbono`, letra `x` ampliada um tom acima do fundo e frase direta. |
| `feed-06-contato` | `1080 × 1350` | Fechamento de carrossel | Pergunta de abertura, duas linhas de apoio e `gfmx.dev` com seta externa. |
| `story-01-chamada` | `1080 × 1920` | Chamada rápida em story | Emblema e texto respeitando `250 px` livres no topo e `340 px` na base. |
| `anuncio-01-horizontal` | `1200 × 630` | Anúncio ou prévia de link | Título em duas partes, botão primário `Iniciar um projeto` e `gfmx.dev`. |
| `slide-01-capa` | `1920 × 1080` | Capa de apresentação | Emblema, título display com Regra do Resultado, linha de apoio e rodapé. |
| `slide-02-conteudo` | `1920 × 1080` | Slide de conteúdo | Título e apoio no eixo da coluna 4 e três cards (`Sites`, `Painéis`, `Sistemas`). |

## 6. Catálogo dos 19 ícones oficiais

Todos os ícones usam traço único, pontas retas, cantos em quina e nenhum preenchimento.

### Interface (`icones/interface/`, caixa `16 × 16`, traço `1,5`)

| Arquivo | Nome | Origem |
|---|---|---|
| `seta-direita.svg` | Avançar | Do site |
| `seta-cima.svg` | Voltar ao topo | Do site |
| `seta-externa.svg` | Link externo (saída do site) | Do site |
| `check.svg` | Concluído | Do site |
| `seta-baixo.svg` | Baixar | Novo |
| `seta-esquerda.svg` | Voltar | Novo |
| `fechar.svg` | Fechar | Novo |
| `mais.svg` | Adicionar | Novo |
| `alerta.svg` | Alerta | Novo |

### Serviços (`icones/servicos/`, caixa `48 × 48`, traço `3,5`, mínimo `40 px`)

| Arquivo | Nome | Origem |
|---|---|---|
| `sites.svg` | Sites | Do site |
| `paineis.svg` | Painéis | Do site |
| `sistemas.svg` | Sistemas | Do site |
| `sem-peso.svg` | Sem peso técnico | Do site |
| `cobranca.svg` | Cobrança | Novo |
| `agenda.svg` | Agenda | Novo |
| `conversa.svg` | Conversa | Novo |
| `resultado.svg` | Resultado | Novo |
| `processo.svg` | Processo | Novo |
| `tempo.svg` | Tempo | Novo |

## 7. Componentes exportados

Disponíveis em `componentes/svg/` e `componentes/png/`:

- Botões (escuro): `botao-primario`, `botao-secundario`, `botao-externo`, `botao-pequeno`.
- Botões (claro): `botao-primario-fundo-claro`, `botao-secundario-fundo-claro`.
- Chips: `chip-oaas`, `chip-saas`, `chip-papel`, `chip-disponivel`, `chip-em-desenvolvimento`.

## 8. Botões e chamadas para ação (CTAs)

- **Estrutura:** verbo no infinitivo e objeto, até quatro palavras, **sem ponto final**.
- **Exemplos aprovados:** `Iniciar um projeto`, `Falar com a gente`, `Chamar no WhatsApp`, `Ver como trabalhamos`.
- **Hierarquia:** um botão primário por peça ou bloco. O secundário acompanha o primário e nunca aparece sozinho em anúncios.
- **Seta:** use `seta-direita` para ação interna e `seta-externa` quando o clique sair do site (ex.: WhatsApp).
- **Peças não clicáveis:** não desenhe botão em posts estáticos de feed. Nesses casos, encerre com `gfmx.dev`.

## 9. Tom de voz por canal

| Canal | Diretriz | Exemplo |
|---|---|---|
| Post | Uma ideia, título com até 10 palavras | Toda a operação em uma única tela. |
| Legenda | Contexto em 2 a 4 frases e uma chamada | Conte qual processo toma tempo da sua equipe: gfmx.dev |
| Anúncio | Resultado e botão, sem parágrafo | Contrate o resultado. · Iniciar um projeto |
| WhatsApp | Direto e pessoal; a saudação aceita vírgula e nome | Olá, Ana. Li sua mensagem e tenho duas perguntas sobre o processo. |
| Proposta | Técnico: processo, escopo, regra de negócio, etapa | A entrega é apresentada por etapa para sua equipe testar. |
| Erro ou problema | O que aconteceu e o que fazer | Este e-mail parece inválido. Confira, por favor. |

Lembretes de texto:

- Títulos levam inicial maiúscula e ponto final (ou interrogação, quando pergunta).
- Sem exclamações, sem emojis e sem hashtags dentro da arte.
- Use a Regra do Resultado no máximo uma vez por peça.

## 10. Nomenclatura oficial

Escreva exatamente assim em toda peça e legenda:

`GFMX Labs` · `OaaS (Outcome-as-a-Service)` · `SaaS (Software-as-a-Service)` · `XPay me` · `Bia Agenda` · `Visão Corban` · `CRMX` · `XCatalog` · `WhatsApp` · `e-mail`

Na primeira menção de um material, escreva `OaaS` por extenso. Nunca estilize `OaaS` ou `SaaS` como caixa-alta forçada.

## 11. Limites gráficos e impressão (CMYK)

- **Sinal (`#ff4f00` / `#a83b13`):** no máximo `2` pontos por peça (check final de processo concluído, ícone de sucesso ou mensagem de erro). Nunca sobre `osso` (contraste `2,79:1`, proibido), fundos, botões, títulos ou links.
- **Letra ampliada:** no máximo `1` por peça, um tom acima do fundo, cortada pela borda, sem rotação.
- **Cores para impressão:** todos os tokens e o arquivo `tokens/gfmx-cores.ase` estão em RGB. Antes de imprimir, faça prova física com a gráfica. O laranja `sinal` (`#ff4f00`) perde brilho na conversão para CMYK e exige validação na prova.
