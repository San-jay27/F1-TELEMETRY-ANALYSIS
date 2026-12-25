@echo off
REM Installs the new cinematic landing page. Backs up the old landing page first.
cd /d "%~dp0"
if not exist "_landing-pending" ( echo Pending folder not found. & pause & exit /b 1 )
set "B=_backup-landing"
if not exist "%B%" mkdir "%B%"
if exist "src\pages\landing.tsx" if not exist "%B%\src\pages\landing.tsx" echo f | xcopy "src\pages\landing.tsx" "%B%\src\pages\landing.tsx" /Y /Q >nul
xcopy "_landing-pending\*" "." /E /Y /I /Q
echo.
echo Installing Lenis (smooth scrolling for the landing page only)...
call npm install lenis@^1.3.26
echo.
echo DONE. Old landing page saved in %B%. To undo, run %B%\revert-landing.bat
pause
