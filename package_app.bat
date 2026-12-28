@echo off
cd /d "%~dp0"
python -m PyInstaller --noconfirm VehicleMaintenance.spec
if errorlevel 1 (
    echo Packaging failed.
    pause
    exit /b 1
)
echo Packaging complete. Check dist\VehicleMaintenance.exe
pause
