@echo off
REM Windows Batch Setup Script for angr
REM =====================================
REM
REM Simplified batch file that calls the PowerShell script
REM
REM Usage: Double-click or run from Command Prompt
REM

echo.
echo ========================================
echo angr Vulnerability Scanner Setup
echo ========================================
echo.
echo This will set up angr on your Windows system.
echo.
echo NOTE: You may need to allow PowerShell script execution.
echo If you encounter errors, run PowerShell as Administrator and execute:
echo   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
echo.
pause

REM Run the PowerShell setup script
powershell.exe -ExecutionPolicy Bypass -File "%~dp0setup_windows.ps1"

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Setup failed! Check the errors above.
    pause
    exit /b 1
)

echo.
echo Setup completed successfully!
echo.
pause
