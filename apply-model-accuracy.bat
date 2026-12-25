@echo off
REM Copies the files that could not be written directly (hard-linked on disk).
cd /d "%~dp0"
xcopy "_model-accuracy-pending\src" "src" /E /Y /I
echo.
echo Done. Now restart:  npm run dev
pause
