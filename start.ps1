$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonExe = "python"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  AI应用枢纽 - 启动中..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

try {
    $pyVersion = & $PythonExe --version 2>&1
    Write-Host "[OK] Python: $pyVersion" -ForegroundColor Green
} catch {
    Write-Host "[FAIL] 未找到 Python，请安装 Python 3.10+" -ForegroundColor Red
    exit 1
}

try {
    $nodeVersion = node --version 2>&1
    Write-Host "[OK] Node.js: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "[FAIL] 未找到 Node.js，请安装 Node.js 18+" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "[...] 安装后端依赖..." -ForegroundColor Yellow
Push-Location "$ProjectRoot\backend"
$pipResult = & $PythonExe -m pip install -r requirements.txt 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] 后端依赖安装成功" -ForegroundColor Green
} else {
    Write-Host "[FAIL] 后端依赖安装失败" -ForegroundColor Red
    Write-Host $pipResult -ForegroundColor Red
    Pop-Location
    exit 1
}
Pop-Location

if (-not (Test-Path "$ProjectRoot\backend\.env")) {
    Copy-Item "$ProjectRoot\backend\.env.example" "$ProjectRoot\backend\.env"
    Write-Host "[!] 请编辑 backend\.env 填入你的 OPENAI_API_KEY（不填也可用关键词匹配模式）" -ForegroundColor Yellow
} else {
    Write-Host "[OK] 配置文件已存在" -ForegroundColor Green
}

Write-Host ""
Write-Host "[...] 安装前端依赖..." -ForegroundColor Yellow
Push-Location "$ProjectRoot\frontend"
$npmResult = npm install 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] 前端依赖安装成功" -ForegroundColor Green
} else {
    Write-Host "[FAIL] 前端依赖安装失败" -ForegroundColor Red
    Write-Host $npmResult -ForegroundColor Red
    Pop-Location
    exit 1
}
Pop-Location

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  依赖安装完成！正在启动服务..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$BackendLog = "$ProjectRoot\backend.log"
$FrontendLog = "$ProjectRoot\frontend.log"

Write-Host "[...] 启动后端服务 (日志: backend.log)..." -ForegroundColor Yellow
$backendJob = Start-Job -Name "AIAppHub-Backend" -ScriptBlock {
    param($exe, $dir, $logFile)
    Set-Location $dir
    & $exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 2>&1 | Out-File -FilePath $logFile -Encoding utf8
} -ArgumentList $PythonExe, "$ProjectRoot\backend", $BackendLog

Start-Sleep -Seconds 3
$backendUp = $false
for ($i = 0; $i -lt 10; $i++) {
    try {
        $req = [System.Net.WebRequest]::Create("http://127.0.0.1:8000/api/health")
        $req.Timeout = 1000
        $resp = $req.GetResponse()
        if ($resp.StatusCode -eq 200) { $backendUp = $true; break }
    } catch { Start-Sleep -Seconds 1 }
}
if ($backendUp) {
    Write-Host "[OK] 后端服务启动: http://localhost:8000" -ForegroundColor Green
} else {
    Write-Host "[FAIL] 后端服务启动失败，请查看 backend.log" -ForegroundColor Red
    Get-Content $BackendLog -Tail 20 | ForEach-Object { Write-Host "  $_" -ForegroundColor Red }
    exit 1
}

Write-Host "[...] 启动前端服务 (日志: frontend.log)..." -ForegroundColor Yellow
$frontendJob = Start-Job -Name "AIAppHub-Frontend" -ScriptBlock {
    param($dir, $logFile)
    Set-Location $dir
    npm run dev 2>&1 | Out-File -FilePath $logFile -Encoding utf8
} -ArgumentList "$ProjectRoot\frontend", $FrontendLog

Start-Sleep -Seconds 3
$frontendUp = $false
for ($i = 0; $i -lt 15; $i++) {
    try {
        $req = [System.Net.WebRequest]::Create("http://127.0.0.1:5173")
        $req.Timeout = 1000
        $resp = $req.GetResponse()
        if ($resp.StatusCode -eq 200) { $frontendUp = $true; break }
    } catch { Start-Sleep -Seconds 1 }
}
if ($frontendUp) {
    Write-Host "[OK] 前端服务启动: http://localhost:5173" -ForegroundColor Green
} else {
    Write-Host "[FAIL] 前端服务启动失败，请查看 frontend.log" -ForegroundColor Red
    Get-Content $FrontendLog -Tail 20 | ForEach-Object { Write-Host "  $_" -ForegroundColor Red }
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  启动完毕！" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  打开浏览器访问:" -ForegroundColor White
Write-Host "    http://localhost:5173" -ForegroundColor Green
Write-Host ""
Write-Host "  首次使用请先在聊天框输入: 初始化数据" -ForegroundColor Yellow
Write-Host ""
Write-Host "  停止服务: Get-Job -Name AIAppHub-* | Stop-Job" -ForegroundColor Gray
Write-Host "  查看日志:" -ForegroundColor Gray
Write-Host "    Get-Content $BackendLog -Tail 50" -ForegroundColor Gray
Write-Host "    Get-Content $FrontendLog -Tail 50" -ForegroundColor Gray
Write-Host "========================================" -ForegroundColor Cyan
