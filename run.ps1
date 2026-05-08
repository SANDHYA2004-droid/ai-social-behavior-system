# AI Social Behavior System - Startup Script
# Runs HTTP API and Dashboard servers using built-in Python libraries

param(
    [string]$Mode = "both"
)

$ProjectRoot = "D:\AI-Social-Behavior-System"
$VenvPath = "$ProjectRoot\.venv"
$ActivateScript = "$VenvPath\Scripts\Activate.ps1"

# Set environment variables for D drive
$env:PIP_CACHE_DIR = "D:\.pip-cache"
$env:TEMP = "D:\temp"
$env:TMP = "D:\temp"
$env:TMPDIR = "D:\temp"

Write-Host "======================================================" -ForegroundColor Cyan
Write-Host "   AI Social Behavior System - Production Launch" -ForegroundColor Cyan
Write-Host "======================================================" -ForegroundColor Cyan
Write-Host ""

# Activate virtual environment
Write-Host "Setting up Python environment..." -ForegroundColor Yellow
& $ActivateScript
Write-Host ""

# Function to start API
function Start-API {
    Write-Host "Starting REST API server..." -ForegroundColor Green
    Write-Host "   Endpoint: http://localhost:8000" -ForegroundColor Gray
    Write-Host "   Health:   http://localhost:8000/health" -ForegroundColor Gray
    Write-Host "   Stats:    http://localhost:8000/stats" -ForegroundColor Gray
    Write-Host ""
    
    Set-Location "$ProjectRoot\api"
    python main.py
}

# Function to start Dashboard
function Start-Dashboard {
    Write-Host "Starting Dashboard server..." -ForegroundColor Green
    Write-Host "   URL: http://localhost:8501" -ForegroundColor Gray
    Write-Host ""
    
    Set-Location "$ProjectRoot\dashboard"
    python server.py
}

# Start based on mode
if ($Mode -eq "api") {
    Start-API
}
elseif ($Mode -eq "dashboard") {
    Start-Dashboard
}
elseif ($Mode -eq "both") {
    Write-Host "Starting both services in separate terminals..." -ForegroundColor Yellow
    Write-Host ""
    
    $apiCmd = "Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned; cd '$ActivateScript'; . '$ActivateScript'; cd '$ProjectRoot\api'; python main.py"
    $dashboardCmd = "Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned; cd '$ActivateScript'; . '$ActivateScript'; cd '$ProjectRoot\dashboard'; python server.py"
    
    # Start API in new terminal
    Write-Host "Starting API server..." -ForegroundColor Green
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $apiCmd
    Start-Sleep -Seconds 3
    
    # Start Dashboard in new terminal
    Write-Host "Starting Dashboard server..." -ForegroundColor Green
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $dashboardCmd
    
    Write-Host ""
    Write-Host "Both services started successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Access the system:" -ForegroundColor Cyan
    Write-Host "   API:       http://localhost:8000" -ForegroundColor Gray
    Write-Host "   Dashboard: http://localhost:8501" -ForegroundColor Gray
}
else {
    Write-Host "Usage: .\run.ps1 -Mode (api|dashboard|both)" -ForegroundColor Red
}
