# Start FastAPI Backend and Dashboard
# Usage: .\run.ps1 -Mode api|dashboard|both

param(
    [string]$Mode = "both"
)

$ErrorActionPreference = "Stop"

# Set execution policy
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

# Activate virtual environment
& "D:\AI-Social-Behavior-System\.venv\Scripts\Activate.ps1"

if ($Mode -eq "api" -or $Mode -eq "both") {
    Write-Host "[START] Starting FastAPI Backend Server..." -ForegroundColor Green
    Start-Process -FilePath "powershell.exe" -ArgumentList "-NoExit", "-Command", "cd D:\AI-Social-Behavior-System\api; uvicorn app:app --reload --host 127.0.0.1 --port 8000"
    Start-Sleep -Seconds 3
}

if ($Mode -eq "dashboard" -or $Mode -eq "both") {
    Write-Host "[START] Starting Dashboard Server..." -ForegroundColor Green
    Start-Process -FilePath "powershell.exe" -ArgumentList "-NoExit", "-Command", "cd D:\AI-Social-Behavior-System\dashboard; python server.py"
    Start-Sleep -Seconds 2
}

if ($Mode -eq "both") {
    Write-Host "[OK] Both servers started successfully!" -ForegroundColor Green
    Write-Host "Backend API: http://127.0.0.1:8000" -ForegroundColor Cyan
    Write-Host "Dashboard: http://localhost:8502" -ForegroundColor Cyan
    Write-Host "API Docs: http://127.0.0.1:8000/docs" -ForegroundColor Cyan
}
