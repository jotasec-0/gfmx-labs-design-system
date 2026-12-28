<#
.SYNOPSIS
  Inicializa o repositório Git local da GFMX Labs, valida os ativos e opcionalmente publica no remoto.
#>
param(
  [string]$Branch = 'main',
  [string]$CommitMessage = 'feat: inicializar repositorio e design system da GFMX Labs v1.0.0',
  [string]$RemoteUrl = ''
)

$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  Write-Error "Git não encontrado no PATH. Instale o Git ou conecte o plugin do GitHub antes de executar este script."
  exit 1
}

Push-Location $Root
try {
  & (Join-Path $PSScriptRoot 'validar-design-system.ps1') -Root $Root
  if ($LASTEXITCODE -ne 0) {
    throw "A validação do design system falhou. Corrija os erros antes de criar o commit."
  }

  if (-not (Test-Path '.git')) {
    git init -b $Branch
  }

  git add .
  $status = git status --porcelain
  if ($status) {
    git commit -m $CommitMessage
  } else {
    Write-Host "Nada para commitar." -ForegroundColor Yellow
  }

  if ($RemoteUrl) {
    $hasOrigin = git remote | Where-Object { $_ -eq 'origin' }
    if ($hasOrigin) {
      git remote set-url origin $RemoteUrl
    } else {
      git remote add origin $RemoteUrl
    }
    git push -u origin $Branch
  }

  Write-Host "Repositório preparado com sucesso em: $Root" -ForegroundColor Green
} finally {
  Pop-Location
}
