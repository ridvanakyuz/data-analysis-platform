@echo off
cd /d "%~dp0backend-data-analysis"
echo [1/3] Virtual environment kontrol ediliyor...
if not exist ".venv" (
    echo [2/3] Virtual environment olusturuluyor...
    python -m venv .venv
)
echo [3/3] Bagimliliklar yukleniyor ve Flask baslatiliyor...
call .venv\Scripts\activate.bat
pip install -r requirements.txt -q
python app.py
pause
