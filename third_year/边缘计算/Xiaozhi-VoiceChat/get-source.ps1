param([Parameter(Mandatory=$true)][string]$Revision)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (Test-Path -LiteralPath '.\firmware-source') { throw 'firmware-source already exists; existing source is preserved.' }
& git clone 'https://github.com/78/xiaozhi-esp32.git' firmware-source
if ($LASTEXITCODE -ne 0) { throw 'Clone failed.' }
& git -C firmware-source checkout --detach $Revision
if ($LASTEXITCODE -ne 0) { throw 'Checkout failed; inspect firmware-source before continuing.' }
& git -C firmware-source rev-parse HEAD | Set-Content -LiteralPath '.\SOURCE_REVISION.txt' -Encoding utf8
if ($LASTEXITCODE -ne 0) { throw 'Could not record source revision.' }
Write-Host 'Official source downloaded. Follow its own README and board configuration.'
