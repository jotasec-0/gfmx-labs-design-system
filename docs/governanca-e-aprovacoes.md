# Governança e aprovações do design system

Este documento separa o que foi derivado diretamente do código atual do site daquilo que foi criado neste pacote e ainda depende de aprovação, lista as fontes legadas proibidas e define o fluxo de manutenção dos arquivos.

## 1. Base derivada do código do site

Conforme `LEIA-ME.md` e `_fonte/gerar.py` (`src/styles/global.css`, `labs.css` e `Button.astro`), vieram do código atual do site:

- **Cores dos dois temas:** tema escuro (padrão) e tema claro, exceto `destaque-cinza`.
- **Tipografia do site:** família `Outfit`, pesos, tracking, entrelinha e escalas fluidas.
- **Raios:** `sm` (`8 px`), `md` (`12 px`), `lg` (`16 px`), `xl` (`20 px`), `2xl` (`24 px`) e `pilula` (`999 px`).
- **Componentes de interface:** botões (primário, secundário, pequeno e estados), chips (categoria, papel, `Disponível` e `Em desenvolvimento`), cards, tiles, destaque, campos, erro e aviso.
- **4 ícones de interface:** `seta-direita`, `seta-cima`, `seta-externa`, `check`.
- **4 ícones de serviço:** `sites`, `paineis`, `sistemas`, `sem-peso`.

Esses itens compõem a linha de base oficial e só devem mudar quando o código do site mudar.

## 2. Itens novos que aguardam aprovação

Os itens abaixo foram criados neste pacote para atender ao marketing e ainda precisam de aprovação formal dos responsáveis antes de serem considerados definitivos:

| Item novo | Onde está | Status |
|---|---|---|
| Assinatura horizontal (`assinatura-osso` e `assinatura-preto`) | `logo/svg/`, `logo/png/` | Aguardando aprovação |
| Área de proteção da logo (`14%` do lado do emblema) | `index.html`, `AGENTS.md` | Aguardando aprovação |
| Tamanhos mínimos da logo (emblema `24 px` / `8 mm`; assinatura `120 px` / `30 mm`) | `index.html`, `AGENTS.md` | Aguardando aprovação |
| Escala de espaços nomeada (`1` a `44`, de `4 px` a `176 px`) | `tokens/tokens.css`, `tokens/base.json` | Aguardando aprovação |
| Escala tipográfica para peças de `1080 px` (`peca-1080`) | `tokens/base.json`, `docs/guia-marketing.md` | Aguardando aprovação |
| Letra ampliada como recurso gráfico | `logo/letras/`, `modelos/svg/feed-05-geometria.svg` | Aguardando aprovação |
| Cor `destaque-cinza` (`#6b6b6b`, apenas para títulos sobre `osso`) | `tokens/tokens.css`, `tokens/cores-*.json` | Aguardando aprovação |
| 5 ícones de interface (`seta-baixo`, `seta-esquerda`, `fechar`, `mais`, `alerta`) | `icones/interface/` | Aguardando aprovação |
| 6 ícones de serviço (`cobranca`, `agenda`, `conversa`, `resultado`, `processo`, `tempo`) | `icones/servicos/` | Aguardando aprovação |
| Tom de voz por canal | `tom-de-voz.md`, `docs/guia-marketing.md` | Aguardando aprovação |
| Todos os 10 modelos editáveis (feed, story, anúncio e slides) | `modelos/svg/`, `modelos/png/` | Aguardando aprovação |

Enquanto um item permanecer em "Aguardando aprovação", ele pode ser usado para testes e protótipos internos, desde que o briefing (`templates/briefing-peca.md`) registre o uso e passe por revisão antes da publicação externa.

## 3. Fontes legadas e conflitos proibidos

As fontes abaixo estão obsoletas ou divergem do site e **não** devem ser usadas como referência por pessoas ou agentes de IA:

- **`output/carrossel-gfmx*`:** utiliza identidade anterior baseada em `Archivo`, `IBM Plex Mono` (`Plex Mono`) e linhas de grade.
- **`rebrandign - start/guides/02-design-system.md`:** contém especificações desatualizadas em relação ao site. Sempre que houver conflito, vale o código do site e este pacote. Divergências conhecidas:
  - Status `Disponível` é verde (`#61db9b` no escuro, `#126b43` no claro).
  - Texto do botão tem `14 px` e peso `500`.
  - Hover do botão primário escurece `14%`.

## 4. Fluxo de manutenção dos arquivos

O repositório mistura arquivos gerados automaticamente e arquivos mantidos à mão. Respeite a origem de cada arquivo para evitar perda de alterações.

### Gerados por `_fonte/gerar.py` (não editar manualmente)

Edite `_fonte/gerar.py` e execute novamente o gerador (conforme instruções no topo do script: `fonttools`, `uharfbuzz` e `CHROME` configurado) para atualizar:

- `tokens/tokens.css`, `tokens/base.json`, `tokens/cores-escuro.json`, `tokens/cores-claro.json`, `tokens/gfmx-cores.ase`
- `logo/svg/*`, `logo/png/*`, `logo/letras/*`
- `icones/interface/*`, `icones/servicos/*`
- `componentes/svg/*`, `componentes/png/*`
- `modelos/svg/*`, `modelos/png/*`

### Mantidos manualmente

- `componentes/componentes.css`
- `index.html`
- `guia.pdf`
- Documentação em Markdown (`README.md`, `LEIA-ME.md`, `CHANGELOG.md`, `AGENTS.md`, `tom-de-voz.md`, `docs/*`, `templates/*`, `.agents/skills/*`)
- Script de validação (`scripts/validar-design-system.ps1`)

## 5. Processo de atualização e validação

1. Verifique se a alteração vem do site (linha de base) ou de uma proposta nova (aprovação necessária).
2. Atualize a fonte correta (`_fonte/gerar.py` para ativos gerados, ou o arquivo manual correspondente).
3. Se mudar tokens, ícones, modelos ou regras, atualize `index.html`, `guia.pdf` e a documentação afetada na mesma entrega.
4. Execute `scripts/validar-design-system.ps1` e confirme zero erros antes de publicar a alteração.
5. Registre a mudança no `CHANGELOG.md` quando houver revisão oficial do pacote.
