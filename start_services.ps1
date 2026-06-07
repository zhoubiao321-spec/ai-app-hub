$ProjectRoot = "D:\Projects\AI-App-Hub"

Write-Host "Starting backend..." -ForegroundColor Cyan
$BackendJob = Start-Job -Name "AIHub-Backend" -ScriptBlock {
    param($dir)
    Set-Location $dir
    python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
} -ArgumentList "$ProjectRoot\backend"

Write-Host "Starting frontend (preview mode)..." -ForegroundColor Cyan
$FrontendJob = Start-Job -Name "AIHub-Frontend" -ScriptBlock {
    param($dir)
    Set-Location $dir
    node node_modules/vite/bin/vite.js preview --host 127.0.0.1 --port 5173
} -ArgumentList "$ProjectRoot\frontend"

Start-Sleep -Seconds 5

Write-Host ""
Write-Host "Services:" -ForegroundColor Green
Write-Host "  Backend:  http://localhost:8000" -ForegroundColor Green
Write-Host "  Frontend: http://localhost:5173" -ForegroundColor Green
Write-Host ""
Write-Host "To stop: Get-Job -Name AIHub-* | Stop-Job" -ForegroundColor Gray
Write-Host "To check: Get-Job -Name AIHub-* | Select-Object Id, Name, State" -ForegroundColor Gray
