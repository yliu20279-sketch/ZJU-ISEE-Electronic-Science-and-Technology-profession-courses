$ErrorActionPreference = 'Stop'
$processRecord = Join-Path $PSScriptRoot '.runtime\desk-process.json'
$running = $false
if (Test-Path -LiteralPath $processRecord) {
    $record = Get-Content -LiteralPath $processRecord -Raw | ConvertFrom-Json
    $deskProcess = Get-Process -Id $record.process_id -ErrorAction SilentlyContinue
    $running = $null -ne $deskProcess -and `
        $deskProcess.StartTime.ToUniversalTime().Ticks.ToString() -eq $record.start_ticks -and `
        $deskProcess.Path -eq (Join-Path $PSScriptRoot '.venv\Scripts\python.exe')
}
if ($running) { Write-Output ('RUNNING: background process PID=' + $deskProcess.Id) }
else { Write-Output 'STOPPED: no matching managed background process. A manually started foreground service is not tracked here.' }
$logPath = Join-Path $PSScriptRoot '.runtime\desk.stderr.log'
if (Test-Path -LiteralPath $logPath) {
    Write-Output 'Recent log lines (may be old if service is stopped; do not assume cloud connection):'
    Get-Content -LiteralPath $logPath -Tail 12 -Encoding utf8
}
