@echo off
REM Adds the full F1 grid (22 drivers) to the driver selector, dashboard and Track Replay.
cd /d "%~dp0"
if not exist "_full-grid-pending" ( echo Pending folder not found. & pause & exit /b 1 )
set "B=_backup-full-grid"
if not exist "%B%" mkdir "%B%"
if exist "src\layouts\dashboard-layout.tsx" if not exist "%B%\src\layouts\dashboard-layout.tsx" echo f | xcopy "src\layouts\dashboard-layout.tsx" "%B%\src\layouts\dashboard-layout.tsx" /Y /Q >nul
if exist "src\components\track\team-colors.ts" if not exist "%B%\src\components\track\team-colors.ts" echo f | xcopy "src\components\track\team-colors.ts" "%B%\src\components\track\team-colors.ts" /Y /Q >nul
if exist "src\pages\dashboard.tsx" if not exist "%B%\src\pages\dashboard.tsx" echo f | xcopy "src\pages\dashboard.tsx" "%B%\src\pages\dashboard.tsx" /Y /Q >nul
xcopy "_full-grid-pending\*" "." /E /Y /I /Q
echo.
echo DONE. Old files saved in %B%. To undo, run %B%\revert-full-grid.bat
pause
