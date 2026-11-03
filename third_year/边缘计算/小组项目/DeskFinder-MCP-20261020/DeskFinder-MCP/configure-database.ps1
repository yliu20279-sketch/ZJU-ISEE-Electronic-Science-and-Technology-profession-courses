param([Parameter(Mandatory = $true)][string]$DatabasePath)
$ErrorActionPreference = 'Stop'
if (![System.IO.Path]::IsPathRooted($DatabasePath)) {
    $DatabasePath = Join-Path $PSScriptRoot $DatabasePath
}
$resolvedDatabase = (Resolve-Path -LiteralPath $DatabasePath).Path
if (!(Test-Path -LiteralPath $resolvedDatabase -PathType Leaf)) { throw 'DatabasePath must point to a file.' }
$configPath = Join-Path $PSScriptRoot 'desk_config.json'
$config = Get-Content -LiteralPath $configPath -Raw -Encoding utf8 | ConvertFrom-Json
$config.database_path = $resolvedDatabase
$config | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $configPath -Encoding utf8
Write-Output ('Database path saved: ' + $resolvedDatabase)
Write-Output 'Run check.ps1 to validate the schema and current records. The database was not modified.'
