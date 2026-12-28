# Changelog

Todas as mudanças relevantes deste repositório são registradas neste arquivo.

## [1.0.0] - 2026-12-28

### Adicionado

- Pacote base do design system da GFMX Labs (91 arquivos) extraído integralmente de `gfmx-design-system.zip`:
  - `tokens/`: `tokens.css`, `base.json`, `cores-escuro.json`, `cores-claro.json` e `gfmx-cores.ase`.
  - `fontes/`: Outfit variável (`.ttf`), versão web (`.woff2`) e licença `OFL.txt`.
  - `logo/`: emblema, assinatura horizontal e letras (`g`, `f`, `m`, `x`) em SVG e PNG.
  - `icones/`: 9 ícones de interface (`16×16`) e 10 ícones de serviço (`48×48`) em SVG.
  - `componentes/`: botões e chips em SVG/PNG transparente e `componentes.css`.
  - `modelos/`: 10 modelos editáveis em SVG e prévias em PNG (feed, story, anúncio e slides).
  - `_fonte/gerar.py`, `index.html`, `guia.pdf`, `LEIA-ME.md` e `tom-de-voz.md`.
- Governança e orquestração agêntica:
  - `AGENTS.md` com contrato operacional para agentes de IA.
  - `.agents/skills/gfmx-marketing/SKILL.md` para fluxo controlado de criação de peças.
  - `docs/guia-marketing.md`, `docs/governanca-e-aprovacoes.md` e `docs/auditoria-pacote.md`.
  - `templates/briefing-peca.md` com briefing e checklist pré-publicação.
- Infraestrutura de repositório e automação:
  - `README.md`, `CHANGELOG.md`, `.gitignore`, `.gitattributes`, `.editorconfig`.
  - `scripts/validar-design-system.ps1` e `scripts/inicializar-git.ps1`.
  - `.github/workflows/validar.yml`.

### Pendente de aprovação

- Assinatura horizontal, área de proteção e tamanhos mínimos da logo.
- Escala de espaços nomeada e escala tipográfica para peças de 1080 px.
- Letra ampliada como recurso gráfico.
- Cor `destaque-cinza` (`#6b6b6b`).
- 5 novos ícones de interface e 6 novos ícones de serviço.
- Tom por canal em `tom-de-voz.md`.
- Todos os 10 modelos em `modelos/`.
