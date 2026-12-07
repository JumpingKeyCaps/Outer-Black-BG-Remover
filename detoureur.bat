@echo off
chcp 65001 >nul
:: %1 représente le fichier glissé-déposé sur le .bat
python "%~dp0detoureur.py" "%1"
timeout /t 3 >nul