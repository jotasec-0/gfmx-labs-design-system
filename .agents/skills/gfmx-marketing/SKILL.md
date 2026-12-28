---
name: gfmx-marketing
description: Fluxo determinístico em 5 etapas para criar peças, textos, anúncios, stories e slides da GFMX Labs usando exclusivamente os ativos, tokens e regras de tom de voz deste repositório.
---

# Fluxo de criação de peças de marketing da GFMX Labs

Use esta skill sempre que precisar planejar, redigir, estruturar ou revisar qualquer material de marketing da GFMX Labs neste repositório.

Antes de iniciar, consulte `AGENTS.md`, `tom-de-voz.md` e `docs/guia-marketing.md`. Nunca use `output/carrossel-gfmx*`, fontes legadas (`Archivo`, `Plex Mono`) ou trechos divergentes de `rebrandign - start/guides/02-design-system.md`.

## Etapa 1: Enquadrar canal, formato e objetivo

1. Defina o objetivo em uma frase orientada ao resultado (antes do mecanismo).
2. Escolha o canal e o formato exato em `docs/guia-marketing.md`:
   - Feed: `1080 × 1350 px`, margem `80 px` (sem botão; fecha com `gfmx.dev`).
   - Story: `1080 × 1920 px`, topo livre `250 px`, base livre `340 px`, lateral `80 px`.
   - Anúncio horizontal: `1200 × 630 px`, margem `64 px` (clicável; botão primário em fator `1,5`).
   - Slides: `1920 × 1080 px`, margem `120 px`, eixo da coluna 4 nos slides de conteúdo.
3. Selecione o modelo base em `modelos/svg/` (um dos 10 modelos oficiais).
4. Defina o tema: escuro (padrão), fundo `osso` (variação de feed) ou claro (documentos/impressos).
5. Abra uma cópia do modelo `templates/briefing-peca.md` para registrar as decisões da peça.

## Etapa 2: Validar produtos, status e provas

1. Identifique se algum produto é citado (`Visão Corban`, `XPay me`, `Bia Agenda`, `CRMX`, `XCatalog`).
2. Confirme o status obrigatório e selecione o chip correspondente:
   - `Visão Corban`: `Disponível` (`chip-disponivel`, verde).
   - `XPay me`, `Bia Agenda`, `CRMX`, `XCatalog`: `Em desenvolvimento` (`chip-em-desenvolvimento`, neutro). Não sugira clientes ativos.
3. Verifique se há números, economia, depoimentos, parcerias ou certificações no briefing. Sem evidência verificável hoje, remova o dado da peça.
4. Bloqueie qualquer promessa absoluta (`"100%"`, `"nunca mais"`, `"garantido"`).

## Etapa 3: Redigir seguindo o tom de voz

1. Escreva segundo os quatro princípios de `tom-de-voz.md`: resultado primeiro, preciso, calmo e sem ruído.
2. Ajuste o texto ao canal (post com até 10 palavras no título; legenda de 2 a 4 frases + `gfmx.dev`; anúncio com resultado e botão sem parágrafo; WhatsApp direto e pessoal).
3. Aplique a Regra do Resultado **no máximo uma vez por peça** (ferramenta ou problema em `cinza` / `destaque-cinza`; resultado em `osso` / `void`).
4. Revise a formatação:
   - Títulos com apenas a inicial maiúscula e ponto final (ou `?`).
   - Botões/CTAs (só em peças clicáveis): verbo no infinitivo + objeto, até 4 palavras, sem ponto.
   - Sem exclamações, sem emojis, sem hashtags dentro da arte e sem palavras da coluna Evite.
   - Grafia oficial dos nomes e `OaaS (Outcome-as-a-Service)` por extenso na primeira menção.

## Etapa 4: Compor com tokens, logo e componentes oficiais

1. Use exclusivamente `Outfit`, cores de `tokens/cores-escuro.json` ou `tokens/cores-claro.json` (ou `tokens/gfmx-cores.ase`), ícones de `icones/interface/` ou `icones/servicos/` e componentes de `componentes/`.
2. Aplique o Fator 2 em peças de `1080 px` (botão padrão `104 px`, chip categoria `56 px`, chip papel/status `52 px`, raios dobrados). Mantenha todo texto com `26 px` ou mais e não use o estilo `rótulo`.
3. Aplique a logo oficial (`logo/svg/` ou `logo/png/`) respeitando cor permitida, área de proteção de `14%` e tamanho mínimo (`24 px` / `8 mm` emblema; `120 px` / `30 mm` assinatura).
4. Restrinja `sinal` (`#ff4f00` / `#a83b13`) a no máximo `2` pontos por peça (check final, ícone de aviso de sucesso ou mensagem de erro), nunca sobre `osso`, fundos, botões, títulos ou links.
5. Mantenha cards planos, sem sombra, no máximo `1` tile de destaque por peça e, se usar letra ampliada (`logo/letras/`), apenas `1` por peça, um tom acima do fundo e sem rotação.
6. Para peças impressas, registre no briefing o aviso de prova física CMYK para o laranja.

## Etapa 5: Auditar e validar antes da entrega

1. Preencha e confira todo o checklist de `templates/briefing-peca.md` e `AGENTS.md`.
2. Verifique se algum item usado está na lista de aprovação pendente em `docs/governanca-e-aprovacoes.md` e sinalize-o claramente na entrega.
3. Se arquivos do repositório foram alterados ou adicionados (tokens, SVGs, CSS, docs estruturais), execute:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\validar-design-system.ps1
```

4. Entregue a peça acompanhada da checagem concluída, do status dos produtos confirmados e de eventuais pendências de aprovação ou prova CMYK.
