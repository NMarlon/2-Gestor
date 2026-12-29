#requires -Version 5.1
<#
.SYNOPSIS
    Instala (ou remove) a tarefa agendada do espelho automatico do pacote
    MegaMan (deterministico, sem IA, sem console visivel).

.DESCRIPTION
    Idempotente: rodar de novo recria a MESMA tarefa
    "IndustriesFlow-EspelhoAutomatico" (-Force), sem duplicar. Nao precisa de
    admin (tarefa do proprio usuario: Register-ScheduledTask no contexto atual).
    Acao: pythonw.exe "scripts\espelho_automatico.py" --once, WorkingDirectory
    C:\MarlonScripts\2-Gestor, repetindo a cada 6 horas por duracao indefinida.
    Nenhuma janela/console: pythonw.exe (regra 26 / DOCS\12-REGRAS-OCULTAS).

.PARAMETER IntervaloHoras
    Intervalo entre execucoes. Default: 6.

.PARAMETER AtLogOn
    Adiciona um gatilho extra no logon do usuario.

.PARAMETER Remover
    Desinstala a tarefa e confirma.

.PARAMETER Python
    Caminho do python.exe (o pythonw.exe ao lado e usado). Default: resolve o
    python do usuario pelo PATH.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts\instalar_espelho_automatico.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts\instalar_espelho_automatico.ps1 -WhatIf

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts\instalar_espelho_automatico.ps1 -Remover
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [ValidateRange(1, 168)]
    [int]$IntervaloHoras = 6,

    [switch]$AtLogOn,

    [switch]$Remover,

    [string]$Python
)

$ErrorActionPreference = 'Stop'

$NomeTarefa = 'IndustriesFlow-EspelhoAutomatico'
$RaizRepo = Split-Path -Parent $PSScriptRoot
$ScriptAuto = Join-Path $PSScriptRoot 'espelho_automatico.py'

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
    if ($PSCmdlet.ShouldProcess($NomeTarefa, 'Remover tarefa agendada')) {
        Unregister-ScheduledTask -TaskName $NomeTarefa -Confirm:$false
        Confirmar-TarefaRemovida
    }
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
if (-not (Test-Path -LiteralPath $ScriptAuto -PathType Leaf)) {
    throw "script do espelho nao encontrado: $ScriptAuto"
}

# --- Acao, gatilhos e configuracoes ------------------------------------------
$acao = New-ScheduledTaskAction `
    -Execute $Pythonw `
    -Argument ('"{0}" --once' -f $ScriptAuto) `
    -WorkingDirectory $RaizRepo

# Gatilho diario com repeticao a cada N horas, sem duracao final (indefinida).
$gatilho = New-ScheduledTaskTrigger -Daily -At (Get-Date).AddMinutes(1)
$repeticao = (New-ScheduledTaskTrigger `
    -Once `
    -At (Get-Date) `
    -RepetitionInterval (New-TimeSpan -Hours $IntervaloHoras)).Repetition
$gatilho.Repetition = $repeticao

$gatilhos = @($gatilho)
if ($AtLogOn) {
    $gatilhos += New-ScheduledTaskTrigger -AtLogOn
}

$config = New-ScheduledTaskSettingsSet `
    -MultipleInstances IgnoreNew `
    -StartWhenAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries

$descricao = 'Espelho automatico do pacote de continuidade do MegaMan (sem IA): le a release pacote-AAAA-MM-DD em NMarlon/MegaMan-Estado, baixa com sha256.txt, extrai e verifica; log em logs\espelho-automatico\ultimo.json. Roda a cada ' + $IntervaloHoras + ' h.'

if ($PSCmdlet.ShouldProcess($NomeTarefa, 'Registrar tarefa agendada (pythonw --once, a cada ' + $IntervaloHoras + ' h)')) {
    Register-ScheduledTask `
        -TaskName $NomeTarefa `
        -Action $acao `
        -Trigger $gatilhos `
        -Settings $config `
        -Description $descricao `
        -Force | Out-Null

    Write-Host ''
    Write-Host "Tarefa '$NomeTarefa' registrada (idempotente, sem duplicar)."
    Get-ScheduledTask -TaskName $NomeTarefa | Format-List TaskName, State, Description
    Get-ScheduledTask -TaskName $NomeTarefa | Select-Object -ExpandProperty Actions |
        Format-List Execute, Arguments, WorkingDirectory
    Get-ScheduledTaskInfo -TaskName $NomeTarefa |
        Format-List LastRunTime, LastTaskResult, NextRunTime, NumberOfMissedRuns
}
else {
    Write-Host ("WhatIf: registraria a tarefa '{0}'." -f $NomeTarefa)
    Write-Host ("  Execute: {0}" -f $Pythonw)
    Write-Host ("  Arguments: `"{0}`" --once" -f $ScriptAuto)
    Write-Host ("  WorkingDirectory: {0}" -f $RaizRepo)
    Write-Host ("  Repeticao: a cada {0} h (duracao indefinida); AtLogOn={1}" -f $IntervaloHoras, [bool]$AtLogOn)
}
exit 0
