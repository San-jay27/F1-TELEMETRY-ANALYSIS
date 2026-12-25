@echo off
REM Fixes the blank Performance Speed Heatmap. Backs up the old file first.
cd /d "%~dp0"
set "B=_backup-heatmap-fix"
if not exist "%B%" mkdir "%B%"
if exist "src\components\dashboard\performance-heatmap.tsx" if not exist "%B%\src\components\dashboard\performance-heatmap.tsx" echo f | xcopy "src\components\dashboard\performance-heatmap.tsx" "%B%\src\components\dashboard\performance-heatmap.tsx" /Y /Q >nul
xcopy "_heatmap-fix-pending\*" "." /E /Y /I /Q
echo.
echo DONE. Old file saved in %B%.
pause
