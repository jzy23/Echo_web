$ErrorActionPreference = "Stop"
$projectRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
if (-not $env:ONSITE_SECRET_KEY) { throw "Set ONSITE_SECRET_KEY before starting Onsite." }
if (-not $env:ONSITE_ALLOWED_HOSTS) { throw "Set ONSITE_ALLOWED_HOSTS to your domain." }
Set-Location (Join-Path $projectRoot "onsite/backend")
& (Join-Path $projectRoot "onsite/.venv/Scripts/waitress-serve.exe") --listen=127.0.0.1:8001 echoosite_backend.wsgi:application
