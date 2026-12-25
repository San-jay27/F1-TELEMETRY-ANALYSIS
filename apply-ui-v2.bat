@echo off
REM Copies the 7 remaining upgraded files into src\ (they could not be written directly).
cd /d "%~dp0"
xcopy "_ui-v2-pending\src" "src" /E /Y /I
echo.
echo Done. Next: run  npm install  and then  npm run dev
pause
