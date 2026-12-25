#requires -Version 5.1
<#
.SYNOPSIS
    Instala (ou remove) a tarefa agendada do vigia de despacho e ociosidade do
    Industries Flow (deterministico, sem IA).

.DESCRIPTION
    Idempotente: rodar de novo atualiza a MESMA tarefa
    "IndustriesFlow-VigiaDespacho" em vez de duplicar. Nao precisa de admin
    (tarefa do proprio usuario, sem console visivel: usa pythonw.exe).

.PARAMETER IntervaloMinutos
    Intervalo entre execucoes. Default: 5.

.PARAMETER Remover
    Desinstala a tarefa e confirma.

.PARAMETER Python
    Caminho do python.exe (o pythonw.exe ao lado e usado). Default: resolve o
    python do usuario pelo PATH.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/instalar_vigia_despacho.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/instalar_vigia_despacho.ps1 -Remover
#>
[CmdletBinding()]
param(
    [ValidateRange(1, 1440)]
    [int]$IntervaloMinutos = 5,

    [switch]$Remover,

    [string]$Python
)

$ErrorActionPreference = 'Stop'

$NomeTarefa = 'IndustriesFlow-VigiaDespacho'
$RaizRepo = Split-Path -Parent $PSScriptRoot
$ScriptVigia = Join-Path $PSScriptRoot 'vigia_despacho.py'

function Confirmar-TarefaRemovida {
    $tarefa = Get-ScheduledTask -TaskName $NomeTarefa -ErrorAction SilentlyContinue
    if ($null -eq $tarefa) {
        Write-Host "Tarefa '$NomeTarefa' removida (nao existe mais)."
    }
    else {
        throw "A tarefa '$NomeTarefa' ainda existe depois da remocao."
    }
}

if ($Remover) {
    $existente = Get-ScheduledTask -TaskName $NomeTarefa -ErrorAction SilentlyContinue
    if ($null -eq $existente) {
        Write-Host "Tarefa '$NomeTarefa' nao existe; nada a remover."
        exit 0
    }
    Unregister-ScheduledTask -TaskName $NomeTarefa -Confirm:$false
    Confirmar-TarefaRemovida
    exit 0
}

# --- Resolve python.exe e o pythonw.exe ao lado ------------------------------
if (-not $Python) {
    $comando = Get-Command python -ErrorAction SilentlyContinue
    if ($null -eq $comando) {
        throw 'Python nao encontrado no PATH. Informe -Python <caminho do python.exe>.'
    }
    $Python = $comando.Source
}
if (-not (Test-Path -LiteralPath $Python -PathType Leaf)) {
    throw "python.exe nao encontrado: $Python"
}
$Pythonw = Join-Path (Split-Path -Parent $Python) 'pythonw.exe'
if (-not (Test-Path -LiteralPath $Pythonw -PathType Leaf)) {
    throw "pythonw.exe nao encontrado ao lado de $Python"
}
if (-not (Test-Path -LiteralPath $ScriptVigia -PathType Leaf)) {
    throw "script do vigia nao encontrado: $ScriptVigia"
}

# --- Acao, gatilho e configuracoes -------------------------------------------
$acao = New-ScheduledTaskAction `
    -Execute $Pythonw `
    -Argument ('"{0}" executar' -f $ScriptVigia) `
    -WorkingDirectory $RaizRepo

# Gatilho diario com repeticao a cada N minutos por duracao longa (10 anos).
# O PowerShell 5.1 nao expoe -RepetitionInterval no -Daily, mas o padrao de
# repeticao pode ser atribuido ao gatilho diario.
$gatilho = New-ScheduledTaskTrigger -Daily -At (Get-Date).AddMinutes(1)
$repeticao = (New-ScheduledTaskTrigger `
    -Once `
    -At (Get-Date) `
    -RepetitionInterval (New-TimeSpan -Minutes $IntervaloMinutos) `
    -RepetitionDuration (New-TimeSpan -Days 3650)).Repetition
$gatilho.Repetition = $repeticao

$config = New-ScheduledTaskSettingsSet `
    -MultipleInstances IgnoreNew `
    -StartWhenAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 5) `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries

$descricao = 'Vigia de despacho e ociosidade do Industries Flow (sem IA): promove item da fila aprovada, chama o cron-disparar e grava ociosidade.json a cada ' + $IntervaloMinutos + ' min.'

Register-ScheduledTask `
    -TaskName $NomeTarefa `
    -Action $acao `
    -Trigger $gatilho `
    -Settings $config `
    -Description $descricao `
    -Force | Out-Null

Write-Host ''
Write-Host "Tarefa '$NomeTarefa' registrada (idempotente, sem duplicar)."
Get-ScheduledTask -TaskName $NomeTarefa | Format-List TaskName, State, Description
Get-ScheduledTaskInfo -TaskName $NomeTarefa |
    Format-List LastRunTime, LastTaskResult, NextRunTime, NumberOfMissedRuns
exit 0
