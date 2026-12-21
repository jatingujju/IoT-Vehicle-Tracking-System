@echo off
cd /d "%~dp0"
docker compose -p vehiclelab1882 -f compose.yaml down
pause
