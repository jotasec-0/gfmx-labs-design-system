# Contrato operacional para agentes de IA

Este documento define as regras obrigatórias para qualquer agente de IA que produza código, documentação ou material de marketing para a GFMX Labs neste repositório.

A fonte de verdade é este design system, derivado do código atual do site da GFMX Labs.

## 1. Escopo e obrigatoriedade

Ao criar ou revisar interfaces, documentos, peças visuais, roteiros, anúncios, legendas ou apresentações da GFMX Labs, o agente deve usar exclusivamente:

- **Fonte:** `Outfit` (`fontes/Outfit-Variavel.ttf` e `fontes/outfit-latin-wght-normal.woff2`).
- **Tokens:** `tokens/tokens.css`, `tokens/base.json`, `tokens/cores-escuro.json`, `tokens/cores-claro.json` e `tokens/gfmx-cores.ase`.
- **Ativos de marca:** arquivos oficiais em `logo/svg/`, `logo/png/` e `logo/letras/`.
- **Ícones:** os 19 ícones oficiais em `icones/interface/` (9) e `icones/servicos/` (10). Não usar ícones de bibliotecas externas.
- **Componentes:** `componentes/componentes.css`, `componentes/svg/` e `componentes/png/`.
- **Modelos:** os 10 SVGs editáveis em `modelos/svg/` e suas prévias em `modelos/png/`.
- **Redação:** regras em `tom-de-voz.md`.

Não invente cores, fontes, raios, sombras, gradientes ou padrões visuais fora deste repositório.

## 2. Fontes legadas proibidas

É proibido usar como referência visual, tipográfica ou estrutural:

- **Carrosséis em `output/carrossel-gfmx*`:** pertencem à identidade anterior, com fontes `Archivo` e `IBM Plex Mono` (`Plex Mono`) e linhas de grade.
- **Conflitos com `rebrandign - start/guides/02-design-system.md`:** sempre que esse guia antigo divergir do código do site, vale o site e este repositório. Exemplos conhecidos de divergência:
  - O status `Disponível` é verde (`#61db9b` no tema escuro e `#126b43` no tema claro), não neutro.
  - O texto do botão tem `14 px` (`.875rem`), peso `500`.
  - O hover do botão primário escurece `14%` (`color-mix` de 86% `osso` com 14% `void`).
- **Bibliotecas externas de ícones** ou fontes substitutas no lugar de `Outfit`.

## 3. Logo, área de proteção e tamanhos mínimos

A logo é formada por quatro letras em grade 2×2, com traço único e cantos retos. A logo é reta; a interface em volta é arredondada.

- **Arquivos oficiais:**
  - Fundo escuro: `logo/svg/assinatura-osso.svg` ou `logo/svg/emblema-osso-transparente.svg` (e versões em `emblema-escuro.svg` quando o fundo próprio for `#0a0a0a`).
  - Fundo claro: `logo/svg/assinatura-preto.svg` ou `logo/svg/emblema-preto-transparente.svg` (e `emblema-claro.svg` quando o fundo próprio for `#ffffff`).
  - Versão PNG em `logo/png/` para ferramentas que não importam SVG com fonte variável.
- **Uso do emblema vs assinatura:** use a assinatura horizontal quando o nome precisa aparecer junto à marca; use o emblema quando o nome já aparece na peça ou no perfil.
- **Área de proteção:** mantenha livres `14%` do lado do emblema ao redor da marca (a mesma medida da calha interna).
- **Tamanhos mínimos:**
  - Emblema: `24 px` na tela e `8 mm` no impresso.
  - Assinatura horizontal: `120 px` na tela e `30 mm` no impresso.
- **Proibições:** não arredonde cantos, não incline, não estique, não pinte de laranja ou verde, não aplique sombra, brilho, contorno ou gradiente, e não altere a ordem ou distância entre as letras.
- **No texto corrido:** escreva `GFMX Labs`.

## 4. Paleta de cores e restrições do Sinal

O tema escuro é o padrão da marca. Use o tema claro em documentos e impressos, ou fundo `osso` para variar o feed.

| Token | Tema escuro | Tema claro | Uso |
|---|---|---|---|
| `void` | `#0a0a0a` | `#ffffff` | Fundo principal |
| `carbono` | `#141414` | `#f7f7f7` | Fundo alternado |
| `superficie` | `#161616` | `#fafafa` | Cards e tiles |
| `superficie-2` | `#1c1c1c` | `#efefef` | Chip de categoria e aviso flutuante |
| `campo` | `#0f0f0f` | `#ffffff` | Campos e palco das demonstrações |
| `grafite` | `#262626` | `#d8d8d8` | Divisória forte |
| `linha` | `#ececec14` (8%) | `#1717171f` (12%) | Borda padrão |
| `linha-forte` | `#ececec29` (16%) | `#1717174d` (30%) | Borda do botão secundário |
| `cinza` | `#8a8a8a` | `#565656` | Texto secundário |
| `osso` | `#ececec` | `#171717` | Texto principal, logo e botão primário |
| `destaque-superficie` | `#ececec` | `#ededed` | Tile de destaque |
| `destaque-titulo` | `#0a0a0a` | `#0a0a0a` | Título no tile de destaque |
| `destaque-texto` | `#3a3a3a` | `#3a3a3a` | Texto no tile de destaque |
| `destaque-cinza` | `#6b6b6b` | `#6b6b6b` | Primeira parte do título sobre `osso` (novo) |
| `sinal` | `#ff4f00` | `#a83b13` | Acento: conclusão e erro |
| `disponivel` | `#61db9b` | `#126b43` | Status `Disponível` |

### Restrições obrigatórias para `sinal` (`#ff4f00` / `#a83b13`)

- **Use apenas em:** check final de um processo concluído, ícone do aviso de sucesso e mensagem de erro.
- **Limite:** no máximo `2` pontos em `sinal` por peça.
- **Nunca use em:** fundos, botões, títulos, links, tons derivados, gradientes ou decoração sem função.
- **Proibição de contraste:** nunca aplique `sinal` (`#ff4f00`) como texto ou ícone sobre `osso` (`#ececec`). O contraste é `2,79:1`, insuficiente e proibido.

### Regras de contraste

- `osso` sobre `void` (escuro): `16,76:1` — qualquer texto.
- `cinza` sobre `void` (escuro): `5,73:1` — qualquer texto.
- `cinza` sobre `superficie` (escuro): `5,24:1` — qualquer texto.
- `sinal` sobre `void` (escuro): `6,01:1` — erro e check.
- `destaque-texto` sobre `osso`: `9,63:1` — qualquer texto.
- `destaque-cinza` sobre `osso`: `4,51:1` — apenas títulos.

Todas as cores são RGB. Para impressão, alerte sobre a necessidade de prova com a gráfica, sobretudo para o laranja, que perde brilho em CMYK.

## 5. Tipografia, Regra do Resultado e composição

- **Família única:** `Outfit` (pesos `400`, `500`, `600` e `700`).
- **Tamanho mínimo em artes de 1080 px:** nenhum texto pode ficar abaixo de `26 px`. O estilo `rótulo` (`12 px` no site, caixa-alta) não deve ser usado em peças de 1080 px.
- **Regra do Resultado:** em títulos de duas partes, a ferramenta ou o problema vem antes, em `cinza` (ou `destaque-cinza` sobre `osso`). O resultado fecha a frase, em `osso` (ou `#0a0a0a` sobre `osso`). Use **no máximo uma vez por peça**.
- **Fator 2:** para levar qualquer componente do site para uma arte de `1080 px`, multiplique medidas, alturas, espaçamentos internos, fontes e raios por `2` (exemplo: botão `52 px` vira `104 px`; raio `20 px` vira `40 px`). Margem padrão de peças `1080×1350`: `80 px`.
- **Letra ampliada:** única ilustração/recurso gráfico permitido. Use apenas uma letra de `logo/letras/` (`g`, `f`, `m` ou `x`) por peça, ampliada e cortada pela borda, **um tom acima do fundo** e **sem girar**.
- **Superfícies:** cards e tiles são planos, com borda fina e sem sombra. Use no máximo um tile de destaque (`destaque-superficie`) por peça.
- **Botões:** um botão primário por peça ou bloco; o secundário nunca aparece sozinho em anúncios. Só desenhe botão em peças clicáveis (como anúncios). Em posts estáticos de feed, use `gfmx.dev`.

## 6. Tom de voz, nomes e redação

Siga integralmente `tom-de-voz.md`. Regras críticas:

- **Quatro princípios:** resultado primeiro, preciso, calmo e sem ruído.
- **Sem exclamações:** não use ponto de exclamação (`!`), caixa-alta enfática ou urgência artificial.
- **Sem emojis e sem hashtags dentro da arte.**
- **Vocabulário proibido (coluna Evite):** `solução completa`, `transformação digital`, `sinergia`, `plataforma revolucionária`, `ecossistema`, `hub`, `inteligência artificial de ponta`, `o usuário`, `o cliente final`, `agente de IA`, `funcionário digital`, `copiloto`, `Em breve!`, `Lançamento!`, `alavancamos`, `potencializamos`.
- **Formatação:**
  - Títulos: apenas a inicial maiúscula e ponto final (perguntas levam interrogação).
  - Botões/CTAs: verbo no infinitivo e objeto, até quatro palavras, **sem ponto**.
- **Grafia oficial:** `GFMX Labs`, `OaaS (Outcome-as-a-Service)`, `SaaS (Software-as-a-Service)`, `XPay me`, `Bia Agenda`, `Visão Corban`, `CRMX`, `XCatalog`, `WhatsApp`, `e-mail`. Na primeira menção, escreva `OaaS` por extenso. Nunca aplique caixa-alta forçada em `OaaS` ou `SaaS`.

## 7. Status de produtos e afirmações com prova

Ao exibir qualquer produto, o **chip de status é obrigatório**.

| Produto | Status atual no repositório | Regra obrigatória |
|---|---|---|
| `Visão Corban` | `Disponível` (chip verde `gfmx-chip--disponivel`) | Confirmar status antes de publicar. |
| `XPay me` | `Em desenvolvimento` (chip neutro `gfmx-chip--andamento`) | Dizer o que faz, mostrar status e não sugerir que já tem clientes. Confirmar antes de publicar. |
| `Bia Agenda` | `Em desenvolvimento` | Mesma regra acima. Confirmar antes de publicar. |
| `CRMX` | `Em desenvolvimento` | Mesma regra acima. Confirmar antes de publicar. |
| `XCatalog` | `Em desenvolvimento` | Mesma regra acima. Confirmar antes de publicar. |

### Afirmações proibidas sem prova

- Não publique números, economia, quantidade de clientes, depoimentos, parcerias ou certificações sem evidência verificável.
- Não use promessas absolutas como `"100%"`, `"nunca mais"` ou `"garantido"`.

## 8. Governança de alterações

- Não altere arquivos gerados manualmente se a fonte for `_fonte/gerar.py`. Consulte `docs/governanca-e-aprovacoes.md` para distinguir arquivos gerados de arquivos mantidos à mão.
- Itens marcados como novos neste pacote aguardam aprovação formal antes de se tornarem definitivos. Não os expanda silenciosamente.

## 9. Checklist pré-publicação

Antes de entregar qualquer peça ou alteração, verifique:

- [ ] A peça usa exclusivamente `Outfit`, tokens oficiais, logo oficial e ícones deste repositório?
- [ ] Nenhuma referência legada (`output/carrossel-gfmx*`, `Archivo`, `Plex Mono`, linhas de grade ou conflito com `02-design-system.md`) foi usada?
- [ ] Logo respeita área de proteção de `14%`, cor correta e tamanho mínimo?
- [ ] `sinal` aparece em no máximo `2` pontos e nunca sobre `osso`, fundos, botões, títulos ou links?
- [ ] Em peças de `1080 px`, todo texto tem `26 px` ou mais e os componentes seguem o Fator 2?
- [ ] A Regra do Resultado foi usada no máximo uma vez na peça?
- [ ] Se houver letra ampliada, há apenas uma, um tom acima do fundo e sem rotação?
- [ ] O resultado abre a frase antes do mecanismo, sem palavras da coluna Evite, sem exclamação, sem emojis e sem hashtags na arte?
- [ ] Nomes estão grafados corretamente e `OaaS` foi escrito por extenso na primeira menção?
- [ ] Todo produto exibido traz chip de status correto e confirmado?
- [ ] Toda afirmação, número ou caso citado tem prova verificável hoje?
- [ ] O título tem ponto final (ou interrogação) e o botão não tem ponto?
- [ ] Botão só aparece em peça clicável (feed estático usa `gfmx.dev`)?
- [ ] Para peças impressas, consta o aviso de prova CMYK para o laranja?

## 10. Validação técnica do repositório

Sempre que adicionar ou modificar ativos, tokens, SVGs ou documentos estruturais, execute o script de validação em PowerShell na raiz do repositório:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\validar-design-system.ps1
```

No PowerShell 7+:

```powershell
pwsh ./scripts/validar-design-system.ps1
```

O script confere arquivos obrigatórios, validade dos JSON DTCG, paridade entre `tokens/tokens.css` e `tokens/cores-*.json`, cabeçalho binário `ASEF` de `tokens/gfmx-cores.ase`, contraste WCAG (incluindo a proibição de `sinal` sobre `osso`), XML e `viewBox` de todos os SVGs, contagem de ativos, referências locais em `index.html` e `tokens.css`, e ausência de fontes legadas (`Archivo`, `Plex Mono`, `IBM Plex`) nos arquivos de produção.

Qualquer erro retornado deve ser corrigido antes de concluir a tarefa.
