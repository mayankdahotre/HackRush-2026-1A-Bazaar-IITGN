@echo off
REM Run this from repository root: C:\Users\Mayank Dahotre\Desktop\HR 1A

echo.
echo === Bazaar@IITGN Full Run Script ===

echo [1] Starting Django backend on port 8000...
cd /d "%~dp0backend"
start "Django Backend" cmd /k "python manage.py runserver 8000"

echo [2] Starting Next.js frontend on port 3000 (fallback 3001)...
cd /d "%~dp0frontend"
start "Next.js Frontend" cmd /k "npm run dev"

echo [3] Waiting 5 seconds for servers to start...
ping -n 6 127.0.0.1 >nul

echo [4] Health check
powershell -command "try { $h = Invoke-WebRequest -Uri 'http://localhost:8000/api/health/' -UseBasicParsing -TimeoutSec 5; Write-Host 'API Health:' $h.Content } catch { Write-Host 'API Health failed (backend may not be ready).'; exit 1 }"

echo [5] Items check
powershell -command "try { $i = Invoke-WebRequest -Uri 'http://localhost:8000/api/items/' -UseBasicParsing -TimeoutSec 5; Write-Host 'Items endpoint returns:'; $i.Content } catch { Write-Host 'Items endpoint failed'; exit 1 }"

echo.
echo Opening browser windows at http://localhost:3001, http://localhost:8000/api/health/, http://localhost:8000/api/items/...
start "" "http://localhost:3001"
start "" "http://localhost:8000/api/health/"
start "" "http://localhost:8000/api/items/"

echo === Done ===
pause