@echo off
cd /d "%~dp0"
docker compose -p vehiclelab1882 -f compose.yaml up -d
if errorlevel 1 goto error
echo Waiting for vehicle data...
for /L %%i in (1,1,45) do (
  curl.exe --noproxy "*" --max-time 2 -fsS http://127.0.0.1:1882/position 2>nul | findstr /C:"locked" >nul
  if not errorlevel 1 goto ready
  timeout /t 2 /nobreak >nul
)
:error
docker compose -p vehiclelab1882 -f compose.yaml logs --tail 40
pause
exit /b 1
:ready
echo Open http://127.0.0.1:1882/vehicle
start "" "http://127.0.0.1:1882/vehicle"
pause
