param([string]$PythonExe)
$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$pythonPath = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'

if (!(Test-Path -LiteralPath $pythonPath)) {
    $probe = 'import sys; assert sys.version_info[:2] == (3, 12); print(sys.executable)'
    if ($PythonExe) {
        $resolvedPython = & $PythonExe -c $probe
    } elseif (Get-Command py -ErrorAction SilentlyContinue) {
        $resolvedPython = & py -3.12 -c $probe
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        $resolvedPython = & python -c $probe
    } else {
        throw 'Install Python 3.12 for Windows first, or supply -PythonExe with its full path.'
    }
    if ($LASTEXITCODE -ne 0 -or !$resolvedPython) { throw 'Python 3.12 was not found. Use -PythonExe with its full path.' }
    & ([string]$resolvedPython).Trim() -m venv (Join-Path $PSScriptRoot '.venv')
    if ($LASTEXITCODE -ne 0) { throw 'Unable to create the local Python environment.' }
}
& $pythonPath -c 'import sys; assert sys.version_info[:2] == (3, 12)'
if ($LASTEXITCODE -ne 0) { throw 'This package requires a Python 3.12 environment.' }
& $pythonPath -m pip install -r (Join-Path $PSScriptRoot 'requirements.txt')
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed. Check network access and the pip error above, then run setup again.' }
& $pythonPath -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Dependency compatibility check failed.' }
if (!(Test-Path -LiteralPath (Join-Path $PSScriptRoot '.env'))) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot '.env.example') -Destination (Join-Path $PSScriptRoot '.env')
}
Write-Output 'Environment ready. Configure database_path and .env, then run check.ps1 before starting.'
