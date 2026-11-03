$ErrorActionPreference = 'Stop'
$processRecord = Join-Path $PSScriptRoot '.runtime\desk-process.json'
if (!(Test-Path -LiteralPath $processRecord)) { Write-Output 'No managed background service recorded.'; return }
$record = Get-Content -LiteralPath $processRecord -Raw | ConvertFrom-Json
$deskProcess = Get-Process -Id $record.process_id -ErrorAction SilentlyContinue
if (!$deskProcess) { Write-Output 'Desk MCP is already stopped.'; return }
$expectedPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if ($deskProcess.StartTime.ToUniversalTime().Ticks.ToString() -ne $record.start_ticks `
    -or $deskProcess.Path -ne $expectedPython -or $record.python_path -ne $expectedPython) {
    throw 'Process identity differs from the recorded instance; nothing was stopped.'
}
taskkill /PID $deskProcess.Id /T /F
if ($LASTEXITCODE -ne 0) { throw 'Unable to stop Desk MCP.' }
Remove-Item -LiteralPath $processRecord
