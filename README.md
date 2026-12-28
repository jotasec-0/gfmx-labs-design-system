# Design system da GFMX Labs

Repositório oficial do design system e das regras de criação de material de marketing da **GFMX Labs**.

Todo material visual, textual ou de interface deve se basear exclusivamente nos tokens, ativos, componentes e diretrizes deste repositório.

Consulte `index.html` no navegador ou `guia.pdf` para a visão visual completa.

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `index.html` | Manual visual interativo do design system (abra no navegador) |
| `guia.pdf` | Versão em PDF do manual (14 páginas) |
| `LEIA-ME.md` | Notas originais do pacote de design |
| `tom-de-voz.md` | Diretrizes oficiais de escrita, vocabulário e tom por canal |
| `AGENTS.md` | Regras obrigatórias para agentes de IA que gerarem peças ou código |
| `tokens/` | Tokens em CSS (`tokens.css`), JSON DTCG (`base.json`, `cores-escuro.json`, `cores-claro.json`) e amostras Adobe (`gfmx-cores.ase`) |
| `fontes/` | Fonte Outfit variável (`.ttf`), versão web (`.woff2`) e licença (`OFL.txt`) |
| `logo/` | Emblema, assinatura horizontal e letras isoladas em SVG e PNG |
| `icones/` | 9 ícones de interface (`16×16`) e 10 ícones de serviço (`48×48`) em SVG |
| `componentes/` | Botões e chips em SVG/PNG transparente e biblioteca completa em `componentes.css` |
| `modelos/` | 10 modelos editáveis (SVG) e prévias (PNG): feed, story, anúncio e slides |
| `_fonte/gerar.py` | Script Python gerador de tokens, logo, ícones, componentes e modelos |
| `docs/` | Auditoria do pacote, guia operacional de marketing e matriz de aprovações |
| `templates/` | Modelo de briefing e checklist de validação de peça |
| `.agents/skills/gfmx-marketing/` | Skill agêntica para criação controlada de material de marketing |
| `scripts/` | Validador automatizado do design system e script de inicialização do Git |
| `.github/workflows/validar.yml` | Verificação automatizada (CI) para GitHub Actions |

## Como usar

### Marketing e design

- **Figma:** instale `fontes/Outfit-Variavel.ttf` e importe o SVG desejado de `modelos/svg/`. O texto entra editável. Os arquivos `tokens/*.json` seguem o formato DTCG (compatível com plugins como Tokens Studio).
- **Illustrator e Photoshop:** importe `tokens/gfmx-cores.ase` no painel Amostras. Ao redimensionar logo ou ícones no Illustrator, ative "Dimensionar traçados e efeitos".
- **Canva:** use a fonte Outfit e os PNGs de `logo/png/` e `componentes/png/`, usando `modelos/png/` apenas como referência de composição.

### Código

Carregue os tokens antes dos componentes:

```html
<link rel="stylesheet" href="tokens/tokens.css">
<link rel="stylesheet" href="componentes/componentes.css">
```

O tema escuro é o padrão (`:root` e `[data-tema="escuro"]`). Para alternar para o tema claro, aplique `data-tema="claro"`.

### Validação do repositório

No Windows (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\validar-design-system.ps1
```

O validador verifica: integridade de arquivos obrigatórios, sintaxe JSON, paridade de tokens entre `tokens.css` e JSON, contraste WCAG dos pares oficiais, validade XML/viewBox dos SVGs, referências locais em `index.html`, cabeçalho do arquivo `.ase` e ausência de referências legadas em ativos de produção.

### Regerar ativos a partir da fonte

```bash
pip install fonttools uharfbuzz
CHROME=/caminho/do/chrome python3 _fonte/gerar.py
```

Arquivos mantidos manualmente: `componentes/componentes.css`, `index.html`, `guia.pdf`, `tom-de-voz.md`, `LEIA-ME.md`, `docs/`, `templates/` e `AGENTS.md`.

## Regras essenciais

- **Exclusividade:** não use os carrosséis antigos (`output/carrossel-gfmx*`) nem fontes/elementos legados (Archivo, Plex Mono, linhas de grade).
- **Fonte única:** Outfit em tudo.
- **Acento (`sinal`):** `#ff4f00` (escuro) e `#a83b13` (claro) marcam apenas conclusão e erro, no máximo dois pontos por peça. Nunca sobre `osso` (contraste 2,79:1).
- **Status de produto:** obrigatório ao exibir produto. Confirme o status antes de publicar (`XPay me`, `Bia Agenda`, `CRMX` e `XCatalog` constam como **Em desenvolvimento**; `Visão Corban` consta como **Disponível**).
- **Impressão:** os valores são RGB. Faça prova gráfica antes de imprimir, especialmente do laranja, que perde brilho em CMYK.

Veja `docs/governanca-e-aprovacoes.md` para a lista completa de itens novos pendentes de aprovação.

## Publicação no GitHub

Quando `git` estiver instalado na máquina:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\inicializar-git.ps1
```

Para vincular um repositório remoto e enviar:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\inicializar-git.ps1 -RemoteUrl "https://github.com/jotasec-0/gfmx-labs-design-system.git"
```
