<#
  oc-brief.ps1 — canal oficial gestor -> OpenCode.

  Uso:
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\oc-brief.ps1 `
      -Dir "C:\MarlonScripts\1-Mini-Projetos\Hermes-Mobile" `
      -Brief ".\briefs\2026-11-20-mono-hermes.md"

  Parametros:
    -Dir <caminho>      diretorio de trabalho do OpenCode (obrigatorio)
    -Brief <caminho>    arquivo do brief UTF-8 (obrigatorio)
    -LogPath <caminho>  log da sessao (default: <Dir>\logs\oc-<timestamp>.log)
    -Agent <nome>       agente do OpenCode (opcional)
    -NoAuto             nao passa --auto ao opencode run
    -Standalone         passa --standalone
    -PrintLogs          passa --print-logs
    -TimeoutSec <int>   timeout em segundos; 0/ausente = automatico proporcional
                        ao tamanho do brief:
                        min(7200, max(900, 300 + [int](chars / 20)))
    -Detach             inicia o trabalho (mesmo brief/log, opencode run) num
                        processo filho oculto e retorna imediatamente; grava o
                        PID em <LogPath>.pid e o filho grava o exit code em
                        <LogPath>.exit (124 em timeout).
    -Check              valida caminhos/parametros, calcula o timeout e imprime
                        "[oc-brief] check ok timeout=<segundos> chars=<n>", sai 0
                        sem chamar o OpenCode.

  Regra: ordem longa usa timeout proporcional/background; nao e morta aos 600 s.
  - Le o brief de um arquivo UTF-8 (evita inferno de quoting).
  - Resolve a versao mais nova de opencode-cli.exe sozinho.
  - Sessao arquivada: nao polui a lista de sessoes do usuario.
  - stdout vai para o console E para -LogPath (default: <Dir>\logs\oc-<timestamp>.log).
  - Em timeout encerra a arvore do opencode-cli (taskkill /T /F) e sai 124.
#>
param(
  [Parameter(Mandatory = $true)][string]$Dir,
  [Parameter(Mandatory = $true)][string]$Brief,
  [string]$LogPath,
  [string]$Agent,
  [switch]$NoAuto,
  [switch]$Standalone,
  [switch]$PrintLogs,
  [int]$TimeoutSec = 0,
  [switch]$Detach,
  [switch]$Check
)

$ErrorActionPreference = 'Stop'

function ConvertTo-ArgToken([string]$token) {
  if ($null -eq $token -or $token -eq '') { return '""' }
  if ($token -match '^[A-Za-z0-9_./:\\-]+$') { return $token }
  return '"' + ($token -replace '"', '\"') + '"'
}

function Write-WorkerExit([int]$code) {
  $exitFile = $env:OC_BRIEF_EXIT_FILE
  if ($exitFile) {
    try { [System.IO.File]::WriteAllText($exitFile, [string]$code) } catch { }
  }
}

if (-not (Test-Path -LiteralPath $Dir -PathType Container)) { throw "Diretorio inexistente: $Dir" }
if (-not (Test-Path -LiteralPath $Brief -PathType Leaf)) { throw "Brief inexistente: $Brief" }
if ($TimeoutSec -lt 0) { throw "TimeoutSec invalido: $TimeoutSec" }

$dirFull = (Resolve-Path -LiteralPath $Dir).ProviderPath
$briefFull = (Resolve-Path -LiteralPath $Brief).ProviderPath

$prompt = Get-Content -LiteralPath $Brief -Raw -Encoding UTF8
if ([string]::IsNullOrWhiteSpace($prompt)) { throw "Brief vazio: $Brief" }

if ($TimeoutSec -gt 0) {
  $timeout = $TimeoutSec
} else {
  $timeout = [Math]::Min(7200, [Math]::Max(900, 300 + [int]($prompt.Length / 20)))
}

$cliRoot = Join-Path $env:APPDATA 'ai.opencode.desktop\cli'
$exe = Get-ChildItem -LiteralPath $cliRoot -Directory -ErrorAction SilentlyContinue |
  Sort-Object { [version]($_.Name -replace '[^0-9.].*$', '') } -Descending |
  ForEach-Object { Join-Path $_.FullName 'opencode-cli.exe' } |
  Where-Object { Test-Path -LiteralPath $_ } |
  Select-Object -First 1
if (-not $exe) { throw "opencode-cli.exe nao encontrado em $cliRoot" }

if ($Check) {
  Write-Output "[oc-brief] check ok timeout=$timeout chars=$($prompt.Length)"
  exit 0
}

if (-not $LogPath) {
  $logDir = Join-Path $Dir 'logs'
  if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir | Out-Null }
  $LogPath = Join-Path $logDir ("oc-" + (Get-Date -Format 'yyyyMMdd-HHmmss') + ".log")
}

if ($Detach) {
  $exitFile = "$LogPath.exit"
  Remove-Item -LiteralPath $exitFile -Force -ErrorAction SilentlyContinue
  $psExe = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
  if (-not (Test-Path -LiteralPath $psExe)) { $psExe = (Get-Process -Id $PID).Path }
  $childArgs = @(
    '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $PSCommandPath,
    '-Dir', $dirFull, '-Brief', $briefFull,
    '-LogPath', $LogPath, '-TimeoutSec', [string]$timeout
  )
  if ($NoAuto) { $childArgs += '-NoAuto' }
  if ($Agent) { $childArgs += @('-Agent', $Agent) }
  if ($Standalone) { $childArgs += '-Standalone' }
  if ($PrintLogs) { $childArgs += '-PrintLogs' }
  $childLine = ($childArgs | ForEach-Object { ConvertTo-ArgToken $_ }) -join ' '
  $prevExitFile = $env:OC_BRIEF_EXIT_FILE
  $env:OC_BRIEF_EXIT_FILE = $exitFile
  try {
    $proc = Start-Process -FilePath $psExe -ArgumentList $childLine -WindowStyle Hidden -PassThru
  }
  finally {
    if ($null -eq $prevExitFile) {
      Remove-Item Env:OC_BRIEF_EXIT_FILE -ErrorAction SilentlyContinue
    } else {
      $env:OC_BRIEF_EXIT_FILE = $prevExitFile
    }
  }
  [System.IO.File]::WriteAllText("$LogPath.pid", [string]$proc.Id)
  Write-Output "[oc-brief] detach pid=$($proc.Id) log=$LogPath"
  exit 0
}

Push-Location -LiteralPath $Dir
try {
  # O opencode-cli resolve o cwd por $env:PWD. Vindo do bash/MSYS ele chega como
  # /c/... e o binario nativo falha em "change directory". Normalizamos.
  $env:PWD = (Get-Location).ProviderPath
  $env:OLDPWD = $env:PWD
  # PATH do processo pai pode ter o git do WindowsApps (MSIX) na frente; esse
  # binario nega execucao fora do package ("Acesso negado"), quebrando qualquer
  # comando git do agente. Colocamos o Git for Windows real na frente do PATH.
  $gitCmd = 'C:\Program Files\Git\cmd'
  if (Test-Path -LiteralPath (Join-Path $gitCmd 'git.exe')) {
    $env:PATH = $gitCmd + ';' + (($env:PATH -split ';' | Where-Object { $_ -and $_ -notlike '*WindowsApps*HermesAgent*\git*' }) -join ';')
  }

  $cliArgs = @('run')
  if (-not $NoAuto) { $cliArgs += '--auto' }
  if ($Agent) { $cliArgs += @('--agent', $Agent) }
  $cliArgs += '--archived'
  if ($Standalone) { $cliArgs += '--standalone' }
  if ($PrintLogs) { $cliArgs += '--print-logs' }
  # O brief NAO vai como argumento: o PowerShell 5.1 nao escapa aspas ao montar a
  # linha de comando de um .exe nativo e um brief de 16 KB com aspas chegou ao CLI
  # como mensagem vazia (ele imprimiu o help e saiu 1). Vai por stdin, que o
  # `opencode run` le quando nao recebe mensagem — testado em 25/11 com 2.3.2.
  $argLine = ($cliArgs | ForEach-Object { ConvertTo-ArgToken $_ }) -join ' '

  Write-Host "[oc-brief] exe=$exe"
  Write-Host "[oc-brief] dir=$Dir"
  Write-Host "[oc-brief] brief=$Brief ($($prompt.Length) chars)"
  Write-Host "[oc-brief] timeout=${timeout}s"
  Write-Host "[oc-brief] log=$LogPath"
  Write-Host '[oc-brief] ---- inicio da resposta do OpenCode ----'

  # Log UTF-8 sem BOM: legivel e ainda transmite ao vivo.
  $sw = New-Object System.IO.StreamWriter($LogPath, $true, (New-Object System.Text.UTF8Encoding($false)))
  $sw.AutoFlush = $true
  $errLines = New-Object 'System.Collections.Generic.List[string]'
  $code = 1
  try {
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $exe
    $psi.Arguments = $argLine
    $psi.UseShellExecute = $false
    $psi.RedirectStandardInput = $true
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.CreateNoWindow = $true
    $psi.WorkingDirectory = (Get-Location).ProviderPath
    $proc = New-Object System.Diagnostics.Process
    $proc.StartInfo = $psi
    [void]$proc.Start()

    # stdin em UTF-8 (sem BOM): acentos do brief chegam intactos ao CLI.
    $stdin = New-Object System.IO.StreamWriter($proc.StandardInput.BaseStream, (New-Object System.Text.UTF8Encoding($false)))
    $stdin.Write($prompt)
    $stdin.Flush()
    $stdin.Close()

    $outTask = $proc.StandardOutput.ReadLineAsync()
    $errTask = $proc.StandardError.ReadLineAsync()
    $stdoutOpen = $true
    $stderrOpen = $true
    $timedOut = $false
    $deadline = [DateTime]::UtcNow.AddSeconds($timeout)

    while ($true) {
      if (-not $timedOut -and [DateTime]::UtcNow -ge $deadline -and -not $proc.HasExited) {
        $timedOut = $true
        break
      }
      $tasks = New-Object 'System.Collections.Generic.List[System.Threading.Tasks.Task]'
      if ($stdoutOpen) { $tasks.Add($outTask) }
      if ($stderrOpen) { $tasks.Add($errTask) }
      if ($tasks.Count -gt 0) {
        $waitMs = 200
        $remainMs = [int]($deadline - [DateTime]::UtcNow).TotalMilliseconds
        if ($remainMs -lt 1) { $remainMs = 1 }
        if ($remainMs -lt $waitMs) { $waitMs = $remainMs }
        [void][System.Threading.Tasks.Task]::WaitAny($tasks.ToArray(), $waitMs)
      } else {
        Start-Sleep -Milliseconds 100
      }
      if ($stdoutOpen -and $outTask.IsCompleted) {
        $line = $outTask.Result
        if ($null -eq $line) {
          $stdoutOpen = $false
        } else {
          $sw.WriteLine($line)
          Write-Output $line
          $outTask = $proc.StandardOutput.ReadLineAsync()
        }
      }
      if ($stderrOpen -and $errTask.IsCompleted) {
        $line = $errTask.Result
        if ($null -eq $line) {
          $stderrOpen = $false
        } else {
          $errLines.Add($line)
          $errTask = $proc.StandardError.ReadLineAsync()
        }
      }
      if (-not $stdoutOpen -and -not $stderrOpen -and $proc.HasExited) { break }
    }

    if ($timedOut) {
      $killPrev = $ErrorActionPreference
      $ErrorActionPreference = 'SilentlyContinue'
      try {
        & taskkill.exe /PID $proc.Id /T /F 2>&1 | Out-Null
      } finally {
        $ErrorActionPreference = $killPrev
      }
      try { if (-not $proc.HasExited) { $proc.Kill() } } catch { }
      try { [void]$proc.WaitForExit(5000) } catch { }
      $code = 124
      $msg = "[oc-brief] timeout=${timeout}s atingido; arvore do opencode-cli encerrada (exit 124)"
      Write-Host $msg
      $sw.WriteLine($msg)
    } else {
      $proc.WaitForExit()
      $code = $proc.ExitCode
    }

    if ($errLines.Count -gt 0) {
      $errText = ($errLines.ToArray() -join [Environment]::NewLine)
      Write-Host $errText
      $sw.WriteLine('---- stderr ----')
      $sw.WriteLine($errText)
    }
  }
  finally {
    $sw.Close()
  }

  Write-Host '[oc-brief] ---- fim da resposta do OpenCode ----'
  Write-Host "[oc-brief] exit=$code"
  Write-WorkerExit $code
  exit $code
}
catch {
  Write-WorkerExit 1
  throw
}
finally {
  Pop-Location
}
