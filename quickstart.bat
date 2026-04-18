@echo off
echo ==========================================
echo    SpamGuard Pro: Windows Quick Start
echo ==========================================

echo [1/3] Installing Professional AI Dependencies...
pip install -r requirements.txt

echo [2/3] Preparing Intelligence Database...
cd spamproject
python manage.py makemigrations spamapp
python manage.py migrate

echo [3/3] Launching SpamGuard AI Engine...
echo Dashboard will be available at http://127.0.0.1:8000/
python manage.py runserver

pause
