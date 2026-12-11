$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Python 3.13+ is required. Install it from python.org or the Microsoft Store."
}

py -3.13 -m venv backend\.venv
& backend\.venv\Scripts\python.exe -m pip install --upgrade pip
& backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt

Push-Location frontend
npm.cmd install
Pop-Location

Copy-Item .env.example .env -ErrorAction SilentlyContinue
Write-Host "Setup complete. Run: docker compose up --build"
