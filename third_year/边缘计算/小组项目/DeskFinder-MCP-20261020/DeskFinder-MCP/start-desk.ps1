param([switch]$Background)
$ErrorActionPreference = 'Stop'
$pythonPath = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$bridgePath = Join-Path $PSScriptRoot 'mcp_pipe.py'
$serverPath = Join-Path $PSScriptRoot 'desk_mcp.py'
$runtimeDirectory = Join-Path $PSScriptRoot '.runtime'
$processRecord = Join-Path $runtimeDirectory 'desk-process.json'
if (Test-Path -LiteralPath $processRecord) {
    $record = Get-Content -LiteralPath $processRecord -Raw | ConvertFrom-Json
    $existingProcess = Get-Process -Id $record.process_id -ErrorAction SilentlyContinue
    if ($existingProcess -and $existingProcess.StartTime.ToUniversalTime().Ticks.ToString() -eq $record.start_ticks) {
        throw 'Desk MCP is already running. Use status.ps1 or stop-desk.ps1.'
    }
}
& (Join-Path $PSScriptRoot 'check.ps1')
$env:PYTHONUTF8 = '1'
if ($Background) {
    New-Item -ItemType Directory -Path $runtimeDirectory -Force | Out-Null
    $quotedArguments = @('-u', ('"' + $bridgePath + '"'), ('"' + $serverPath + '"'))
    $deskProcess = Start-Process -FilePath $pythonPath -ArgumentList $quotedArguments `
        -WorkingDirectory $PSScriptRoot -WindowStyle Hidden `
        -RedirectStandardOutput (Join-Path $runtimeDirectory 'desk.stdout.log') `
        -RedirectStandardError (Join-Path $runtimeDirectory 'desk.stderr.log') -PassThru
    @{
        process_id = $deskProcess.Id
        start_ticks = $deskProcess.StartTime.ToUniversalTime().Ticks.ToString()
        python_path = $pythonPath
    } | ConvertTo-Json | Set-Content -LiteralPath $processRecord -Encoding utf8
    Write-Output ('Desk MCP started. PID=' + $deskProcess.Id)
    Write-Output ('Live log: ' + (Join-Path $runtimeDirectory 'desk.stderr.log'))
} else {
    Push-Location $PSScriptRoot
    try { & $pythonPath -u $bridgePath $serverPath }
    finally { Pop-Location }
}
