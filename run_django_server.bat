@echo off
cls
echo ===============================================
echo   Iniciando servidor Django: Norean App Beta
echo ===============================================

REM === Ir a la carpeta del entorno virtual ===
cd /d "C:\Users\samsung\Desktop\workspace"

REM === Activar el entorno virtual ===
call Scripts\activate

REM === Ir a la carpeta del proyecto Django ===
cd "C:\Users\samsung\Desktop\workspace\projects\norean_app_beta"

REM === Mostrar qué Python se está usando ===
echo.
echo Entorno virtual activo:
where python
echo.

REM === Abrir automáticamente el navegador ===
start http://192.168.1.10:8000


REM === Ejecutar el servidor Django ===
python manage.py runserver 0.0.0.0:8000


REM === Mantener la ventana abierta después de cerrar el servidor ===
echo.
echo ===============================================
echo   Servidor detenido. Cierra esta ventana.
echo ===============================================
pause
