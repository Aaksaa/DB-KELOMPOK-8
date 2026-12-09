# Sengaja kami tulis, ini merupakan script automatisasi untuk menjalankan migrasi database pada windows. 

@echo off
setlocal EnableExtensions

for %%I in ("%~dp0..") do set "MIGRATION_DIR=%%~fI"
set "VENV=%MIGRATION_DIR%\.venv"

pushd "%MIGRATION_DIR%" >nul

if not exist "%VENV%\Scripts\python.exe" (
    echo [launcher] Membuat virtual environment...
    py -3 -m venv "%VENV%" 2>nul
    if not exist "%VENV%\Scripts\python.exe" (
        python -m venv "%VENV%"
    )
)

if not exist "%VENV%\Scripts\python.exe" (
    echo [launcher] Gagal membuat virtual environment. Pastikan Python 3 terpasang.
    popd >nul
    exit /b 1
)

echo [launcher] Memasang dependensi dari requirements.txt...
"%VENV%\Scripts\python.exe" -m pip install --quiet --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
    echo [launcher] Gagal memasang dependensi.
    popd >nul
    exit /b 1
)

echo [launcher] Menjalankan migrasi.py...
"%VENV%\Scripts\python.exe" migrasi.py %*
set "EXIT_CODE=%ERRORLEVEL%"

popd >nul
exit /b %EXIT_CODE%
