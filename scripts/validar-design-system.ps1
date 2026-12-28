<#
.SYNOPSIS
  Valida a integridade técnica e a aderência do repositório ao design system da GFMX Labs.
#>
param(
  [string]$Root = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'
$script:Errors = [System.Collections.Generic.List[string]]::new()
$script:Warnings = [System.Collections.Generic.List[string]]::new()
$script:Checks = 0

function Pass([string]$msg) {
  $script:Checks++
  Write-Host "[OK]   $msg" -ForegroundColor Green
}

function Fail([string]$msg) {
  $script:Checks++
  $script:Errors.Add($msg)
  Write-Host "[ERRO] $msg" -ForegroundColor Red
}

function Warn([string]$msg) {
  $script:Warnings.Add($msg)
  Write-Host "[AVISO] $msg" -ForegroundColor Yellow
}

function Get-RelativeLuminance([string]$hex) {
  $clean = $hex.TrimStart('#')
  if ($clean.Length -ne 6) { return $null }
  $rgb = @(0, 2, 4) | ForEach-Object {
    $v = [Convert]::ToInt32($clean.Substring($_, 2), 16) / 255.0
    if ($v -le 0.03928) { $v / 12.92 } else { [Math]::Pow(($v + 0.055) / 1.055, 2.4) }
  }
  return 0.2126 * $rgb[0] + 0.7152 * $rgb[1] + 0.0722 * $rgb[2]
}

function Get-ContrastRatio([string]$hex1, [string]$hex2) {
  $l1 = Get-RelativeLuminance $hex1
  $l2 = Get-RelativeLuminance $hex2
  if ($null -eq $l1 -or $null -eq $l2) { return $null }
  $hi = [Math]::Max($l1, $l2)
  $lo = [Math]::Min($l1, $l2)
  return [Math]::Round(($hi + 0.05) / ($lo + 0.05), 2)
}

Write-Host "Validando design system em: $Root" -ForegroundColor Cyan

# 1. Arquivos obrigatórios
$requiredFiles = @(
  'README.md',
  'LEIA-ME.md',
  'AGENTS.md',
  'CHANGELOG.md',
  'tom-de-voz.md',
  'index.html',
  'guia.pdf',
  'tokens/tokens.css',
  'tokens/base.json',
  'tokens/cores-escuro.json',
  'tokens/cores-claro.json',
  'tokens/gfmx-cores.ase',
  'fontes/Outfit-Variavel.ttf',
  'fontes/outfit-latin-wght-normal.woff2',
  'fontes/OFL.txt',
  'componentes/componentes.css',
  '_fonte/gerar.py',
  'docs/auditoria-pacote.md',
  'docs/guia-marketing.md',
  'docs/governanca-e-aprovacoes.md',
  'templates/briefing-peca.md',
  '.agents/skills/gfmx-marketing/SKILL.md'
)
foreach ($rel in $requiredFiles) {
  $p = Join-Path $Root $rel
  if (Test-Path -Path $p -PathType Leaf) {
    Pass "Arquivo presente: $rel"
  } else {
    Fail "Arquivo ausente: $rel"
  }
}

# 2. Parse de JSONs DTCG
$jsonFiles = @('tokens/base.json', 'tokens/cores-escuro.json', 'tokens/cores-claro.json')
$parsedJson = @{}
foreach ($rel in $jsonFiles) {
  $p = Join-Path $Root $rel
  try {
    $parsedJson[$rel] = Get-Content -Path $p -Raw -Encoding UTF8 | ConvertFrom-Json
    Pass "JSON válido: $rel"
  } catch {
    Fail "JSON inválido em ${rel}: $($_.Exception.Message)"
  }
}

# 3. Paridade de cores entre tokens.css e cores-*.json
$cssPath = Join-Path $Root 'tokens/tokens.css'
$cssText = Get-Content -Path $cssPath -Raw -Encoding UTF8

function Get-CssBlockColors([string]$blockText) {
  $map = @{}
  foreach ($m in [regex]::Matches($blockText, '--gfmx-([a-z0-9-]+):\s*(#[0-9a-fA-F]{6,8});')) {
    $map[$m.Groups[1].Value] = $m.Groups[2].Value.ToLower()
  }
  return $map
}

$darkBlock = [regex]::Match($cssText, '\[data-tema="escuro"\]\s*\{([^}]+)\}').Groups[1].Value
$lightBlock = [regex]::Match($cssText, '\[data-tema="claro"\]\s*\{([^}]+)\}').Groups[1].Value
$darkCss = Get-CssBlockColors $darkBlock
$lightCss = Get-CssBlockColors $lightBlock

foreach ($mode in @(
  @{ Name = 'escuro'; Json = 'tokens/cores-escuro.json'; Css = $darkCss },
  @{ Name = 'claro';  Json = 'tokens/cores-claro.json';  Css = $lightCss }
)) {
  if ($parsedJson.ContainsKey($mode.Json)) {
    $corObj = $parsedJson[$mode.Json].cor
    $mismatch = 0
    foreach ($prop in $corObj.PSObject.Properties) {
      if ($prop.Name.StartsWith('$')) { continue }
      $jVal = ([string]$prop.Value.'$value').ToLower()
      $cVal = $mode.Css[$prop.Name]
      if ($null -eq $cVal) {
        Fail "Token de cor '$($prop.Name)' ($($mode.Name)) presente em JSON mas ausente em tokens.css"
        $mismatch++
      } elseif ($cVal -ne $jVal) {
        Fail "Divergência de cor '$($prop.Name)' ($($mode.Name)): JSON=$jVal vs CSS=$cVal"
        $mismatch++
      }
    }
    foreach ($k in $mode.Css.Keys) {
      if ($null -eq $corObj.PSObject.Properties[$k]) {
        Fail "Token de cor '$k' ($($mode.Name)) presente em tokens.css mas ausente em $($mode.Json)"
        $mismatch++
      }
    }
    if ($mismatch -eq 0) {
      Pass "Paridade exata de cores ($($mode.Name)): $($mode.Css.Count) tokens"
    }
  }
}

# 4. Verificação do cabeçalho binário ASE (Adobe Swatch Exchange)
$asePath = Join-Path $Root 'tokens/gfmx-cores.ase'
$aseBytes = [System.IO.File]::ReadAllBytes($asePath)
if ($aseBytes.Length -ge 12) {
  $sig = [System.Text.Encoding]::ASCII.GetString($aseBytes, 0, 4)
  if ($sig -eq 'ASEF') {
    Pass "Cabeçalho ASE válido (ASEF, $($aseBytes.Length) bytes)"
  } else {
    Fail "Cabeçalho ASE inválido: '$sig' (esperado 'ASEF')"
  }
} else {
  Fail "Arquivo ASE truncado: $($aseBytes.Length) bytes"
}

# 5. Contraste WCAG dos pares críticos (escuro e claro)
$contrastChecks = @(
  @{ Label = 'escuro: osso / void';              Fg = $darkCss['osso'];           Bg = $darkCss['void'];                Min = 7.0 },
  @{ Label = 'escuro: cinza / void';             Fg = $darkCss['cinza'];          Bg = $darkCss['void'];                Min = 4.5 },
  @{ Label = 'escuro: cinza / superficie';       Fg = $darkCss['cinza'];          Bg = $darkCss['superficie'];          Min = 4.5 },
  @{ Label = 'escuro: sinal / void';             Fg = $darkCss['sinal'];          Bg = $darkCss['void'];                Min = 4.5 },
  @{ Label = 'escuro: disponivel / void';        Fg = $darkCss['disponivel'];     Bg = $darkCss['void'];                Min = 4.5 },
  @{ Label = 'destaque: texto / superficie';     Fg = $darkCss['destaque-texto']; Bg = $darkCss['destaque-superficie']; Min = 4.5 },
  @{ Label = 'destaque: cinza / superficie';     Fg = $darkCss['destaque-cinza']; Bg = $darkCss['destaque-superficie']; Min = 4.5 },
  @{ Label = 'claro: osso / void';               Fg = $lightCss['osso'];          Bg = $lightCss['void'];               Min = 7.0 },
  @{ Label = 'claro: cinza / void';              Fg = $lightCss['cinza'];         Bg = $lightCss['void'];               Min = 4.5 },
  @{ Label = 'claro: sinal / void';              Fg = $lightCss['sinal'];         Bg = $lightCss['void'];               Min = 4.5 },
  @{ Label = 'claro: disponivel / void';         Fg = $lightCss['disponivel'];    Bg = $lightCss['void'];               Min = 4.5 }
)
foreach ($chk in $contrastChecks) {
  $ratio = Get-ContrastRatio $chk.Fg $chk.Bg
  if ($null -ne $ratio -and $ratio -ge $chk.Min) {
    Pass "Contraste $($chk.Label): ${ratio}:1 (mín. $($chk.Min):1)"
  } else {
    Fail "Contraste insuficiente em $($chk.Label): ${ratio}:1 (mín. $($chk.Min):1)"
  }
}

$forbiddenRatio = Get-ContrastRatio $darkCss['sinal'] $darkCss['osso']
if ($forbiddenRatio -lt 3.0) {
  Pass "Regra confirmada — sinal sobre osso tem contraste insuficiente (${forbiddenRatio}:1) e deve permanecer proibido"
}

# 6. Validação XML e viewBox de todos os SVGs
$svgFiles = Get-ChildItem -Path $Root -Recurse -Filter '*.svg' -File
$svgErrors = 0
foreach ($svg in $svgFiles) {
  $rel = $svg.FullName.Substring($Root.Length + 1)
  try {
    [xml]$doc = Get-Content -Path $svg.FullName -Raw -Encoding UTF8
    if ($doc.DocumentElement.LocalName -ne 'svg') {
      Fail "SVG inválido (raiz != svg): $rel"
      $svgErrors++
    } elseif (-not $doc.DocumentElement.GetAttribute('viewBox')) {
      Fail "SVG sem viewBox: $rel"
      $svgErrors++
    }
  } catch {
    Fail "XML inválido em ${rel}: $($_.Exception.Message)"
    $svgErrors++
  }
}
if ($svgErrors -eq 0) {
  Pass "Todos os $($svgFiles.Count) arquivos SVG são XML válidos e possuem viewBox"
}

# 7. Contagem esperada de ativos
$expectedCounts = @(
  @{ Path = 'icones/interface'; Expected = 9 },
  @{ Path = 'icones/servicos';  Expected = 10 },
  @{ Path = 'logo/svg';         Expected = 6 },
  @{ Path = 'logo/png';         Expected = 6 },
  @{ Path = 'logo/letras';      Expected = 4 },
  @{ Path = 'fontes';           Expected = 3 },
  @{ Path = 'modelos/svg';      Expected = 10 },
  @{ Path = 'modelos/png';      Expected = 10 },
  @{ Path = 'componentes/svg';  Expected = 11 },
  @{ Path = 'componentes/png';  Expected = 11 }
)
foreach ($ec in $expectedCounts) {
  $dir = Join-Path $Root $ec.Path
  $actual = (Get-ChildItem -Path $dir -File -ErrorAction SilentlyContinue).Count
  if ($actual -eq $ec.Expected) {
    Pass "Contagem de ativos em $($ec.Path): $actual/$($ec.Expected)"
  } else {
    Fail "Contagem inesperada em $($ec.Path): $actual (esperado $($ec.Expected))"
  }
}

# 8. Referências locais em index.html e tokens.css
$htmlPath = Join-Path $Root 'index.html'
$htmlText = Get-Content -Path $htmlPath -Raw -Encoding UTF8
$refErrors = 0
foreach ($m in [regex]::Matches($htmlText, '(?:href|src)="([^"#]+)"')) {
  $ref = $m.Groups[1].Value
  if ($ref -match '^(https?:|mailto:|data:)' -or $ref -match '\$\{') { continue }
  $target = Join-Path $Root $ref
  if (-not (Test-Path -Path $target)) {
    Fail "Referência quebrada em index.html: $ref"
    $refErrors++
  }
}
# Imagens carregadas via JS no index.html (modelos/png/<nome>.png)
foreach ($m in [regex]::Matches($htmlText, "\['((?:feed|story|anuncio|slide)-[0-9]+-[a-z0-9-]+)',")) {
  $name = $m.Groups[1].Value
  $target = Join-Path $Root "modelos/png/$name.png"
  if (-not (Test-Path -Path $target)) {
    Fail "Prévia PNG referenciada no JS de index.html não encontrada: modelos/png/$name.png"
    $refErrors++
  }
}
# Fonte referenciada em tokens.css
foreach ($m in [regex]::Matches($cssText, 'url\("([^"]+)"\)')) {
  $relFont = $m.Groups[1].Value
  $target = Join-Path (Split-Path $cssPath -Parent) $relFont
  if (-not (Test-Path -Path $target)) {
    Fail "Recurso referenciado em tokens.css não encontrado: $relFont"
    $refErrors++
  }
}
if ($refErrors -eq 0) {
  Pass "Todas as referências locais em index.html e tokens.css existem"
}

# 9. Checagem contra vazamento de fontes legadas em arquivos de produção
$prodFiles = Get-ChildItem -Path @(
  (Join-Path $Root 'tokens'),
  (Join-Path $Root 'componentes'),
  (Join-Path $Root 'modelos/svg'),
  (Join-Path $Root 'logo/svg'),
  (Join-Path $Root 'icones')
) -Recurse -File -Include '*.css','*.json','*.svg'
$legacyHits = 0
foreach ($pf in $prodFiles) {
  $content = Get-Content -Path $pf.FullName -Raw -Encoding UTF8
  if ($content -match '(?i)\b(Archivo|Plex Mono|IBM Plex)\b') {
    Fail "Referência a fonte legada encontrada em $($pf.FullName.Substring($Root.Length + 1))"
    $legacyHits++
  }
}
if ($legacyHits -eq 0) {
  Pass "Nenhuma fonte legada (Archivo / Plex Mono) encontrada em tokens, componentes, logo, ícones ou modelos"
}

Write-Host ""
Write-Host "Resumo: $script:Checks verificações | $($script:Errors.Count) erros | $($script:Warnings.Count) avisos" -ForegroundColor Cyan
if ($script:Errors.Count -gt 0) {
  exit 1
}
exit 0
