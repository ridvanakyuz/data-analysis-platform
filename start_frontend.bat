@echo off
cd /d "%~dp0frontend-data-analysis"
echo [1/2] Node modulleri yukleniyor...
if not exist "node_modules" npm install
echo [2/2] React dev server baslatiliyor...
npm start
pause
