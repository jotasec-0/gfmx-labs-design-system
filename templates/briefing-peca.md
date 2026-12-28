# Briefing e aprovação de peça

Copie este arquivo para cada nova peça ou campanha e preencha antes de produzir e antes de publicar.

## 1. Dados da peça

- **Título interno / identificação:**
- **Responsável:**
- **Data prevista de publicação:**
- **Objetivo (em uma frase, focado no resultado):**
- **Canal:** ( ) Post no feed · ( ) Carrossel · ( ) Story · ( ) Anúncio · ( ) WhatsApp · ( ) Proposta · ( ) Apresentação · ( ) Impresso
- **Formato e dimensão:** ( ) `1080 × 1350` · ( ) `1080 × 1920` · ( ) `1200 × 630` · ( ) `1920 × 1080` · ( ) Outro:
- **Modelo base em `modelos/svg/`:** (ex.: `feed-01-tese`, `feed-03-produto`, `anuncio-01-horizontal`)
- **Tema:** ( ) Escuro (padrão) · ( ) Fundo `osso` · ( ) Claro (documentos/impressos)
- **Destino / clicável?** ( ) Sim (permite botão primário) · ( ) Não (sem botão; usar `gfmx.dev`)

## 2. Verificação de produto e status

Se a peça mencionar qualquer produto da GFMX Labs, preencha abaixo e confirme o status antes de publicar.

- **Produtos citados:** ( ) `Visão Corban` · ( ) `XPay me` · ( ) `Bia Agenda` · ( ) `CRMX` · ( ) `XCatalog` · ( ) Nenhum
- **Status exibido no chip:**
  - `Visão Corban`: `Disponível` (verde) — confirmado hoje? ( ) Sim
  - Produtos em desenvolvimento (`XPay me`, `Bia Agenda`, `CRMX`, `XCatalog`): `Em desenvolvimento` (neutro) — confirmado hoje? ( ) Sim
- **Garantia de escopo:** o texto diz apenas o que o produto faz, sem sugerir clientes ativos ou resultados não provados para itens em desenvolvimento? ( ) Sim · ( ) N/A

## 3. Rascunho de texto

- **Título da peça** (inicial maiúscula, ponto final ou `?`, até 10 palavras no feed):
- **Texto de apoio / corpo:**
- **Legenda** (2 a 4 frases + chamada com `gfmx.dev`, se aplicável):
- **Botão / CTA** (apenas se clicável; verbo no infinitivo + objeto, até 4 palavras, sem ponto):

### Checagem da Regra do Resultado

- [ ] A peça usa título em duas partes (problema/ferramenta em `cinza` ou `destaque-cinza`; resultado em `osso` ou `void`)? ( ) Sim · ( ) Não
- [ ] Se sim, foi usada **no máximo uma vez** nesta peça?

## 4. Checklist visual e de tokens

- [ ] Fonte `Outfit` instalada e aplicada em todo o texto.
- [ ] Nenhuma referência a `output/carrossel-gfmx*`, `Archivo`, `Plex Mono`, linhas de grade ou trechos divergentes de `02-design-system.md`.
- [ ] Cores retiradas exclusivamente de `tokens/cores-escuro.json`, `tokens/cores-claro.json` ou `tokens/gfmx-cores.ase`.
- [ ] Logo oficial (`logo/svg/` ou `logo/png/`) com cor correta, área de proteção de `14%` e tamanho mínimo (`24 px` / `8 mm` emblema; `120 px` / `30 mm` assinatura).
- [ ] Ícones (se houver) apenas de `icones/interface/` ou `icones/servicos/` (serviços com no mínimo `40 px`).
- [ ] Em peças de `1080 px`, todos os textos têm `26 px` ou mais, sem uso do estilo `rótulo`.
- [ ] Componentes convertidos pelo Fator 2 em `1080 px` (ou `1,5` no anúncio `1200 × 630`).
- [ ] Margens e zonas seguras respeitadas (`80 px` feed; `250 px` topo / `340 px` base no story; `64 px` anúncio; coluna 4 nos slides de conteúdo).
- [ ] Cards planos, sem sombra, com no máximo um tile `destaque-superficie` por peça.
- [ ] Se houver letra ampliada (`logo/letras/`), existe apenas uma, um tom acima do fundo e sem rotação.
- [ ] Se a peça for impressa, foi registrada a necessidade de prova CMYK com a gráfica para o laranja.

## 5. Limite do Sinal e acessibilidade (contraste)

- [ ] Quantidade de pontos em `sinal` (`#ff4f00` / `#a83b13`) na peça: `___` (máximo permitido: `2`).
- [ ] Onde `sinal` foi usado: ( ) Check final de conclusão · ( ) Ícone de aviso de sucesso · ( ) Mensagem de erro · ( ) Não usado.
- [ ] Confirmado que `sinal` **não** foi usado em fundos, botões, títulos, links, gradientes ou decoração.
- [ ] Confirmado que `sinal` **não** está sobre `osso` (contraste `2,79:1`, proibido).
- [ ] Se `destaque-cinza` (`#6b6b6b`) foi usado sobre `osso`, está restrito a títulos (`4,51:1`).
- [ ] Todos os demais pares de texto atendem ao contraste mínimo da tabela em `index.html`.

## 6. Checagem de voz, nomes e prova

- [ ] O resultado abre a frase antes do mecanismo?
- [ ] Nenhuma palavra da coluna Evite está no texto (`solução completa`, `transformação digital`, `sinergia`, `plataforma revolucionária`, `ecossistema`, `hub`, `inteligência artificial de ponta`, `o usuário`, `o cliente final`, `agente de IA`, `funcionário digital`, `copiloto`, `Em breve!`, `Lançamento!`, `alavancamos`, `potencializamos`).
- [ ] Sem ponto de exclamação, sem caixa-alta enfática, sem emojis e sem hashtags dentro da arte.
- [ ] Nomes grafados corretamente (`GFMX Labs`, `OaaS (Outcome-as-a-Service)`, `SaaS (Software-as-a-Service)`, `XPay me`, `Bia Agenda`, `Visão Corban`, `CRMX`, `XCatalog`, `WhatsApp`, `e-mail`).
- [ ] `OaaS` escrito por extenso na primeira menção e sem caixa-alta forçada.
- [ ] Título com ponto final (ou `?`) e botão sem ponto.
- [ ] Nenhuma promessa absoluta (`"100%"`, `"nunca mais"`, `"garantido"`).
- [ ] **Evidência / fonte de prova** para todo número, economia, cliente, depoimento, parceria ou certificação citada (ou `Nenhum dado citado`):

## 7. Aprovação

- [ ] Usa apenas itens da linha de base do site, ou registra abaixo quais itens novos (em aprovação) foram utilizados:
  - Itens novos usados:
- **Revisão de redação e prova:** Nome: `________________` · Data: `____/____/______`
- **Revisão visual e tokens:** Nome: `________________` · Data: `____/____/______`
- **Aprovação final:** Nome: `________________` · Data: `____/____/______`
