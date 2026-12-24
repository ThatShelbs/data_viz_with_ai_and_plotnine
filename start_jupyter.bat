@echo off
rem Double-click this file to set up the course and open it in Jupyter.
rem It installs uv if you don't have it, installs the course packages, and opens JupyterLab here.

title Data Viz with AI and plotnine
cd /d "%~dp0"

rem 1. Install uv the first time only
where uv >nul 2>nul
if errorlevel 1 (
    echo uv is not installed yet. Installing it now, this only happens once...
    powershell -NoProfile -ExecutionPolicy ByPass -Command "irm https://astral.sh/uv/install.ps1 | iex"
    set "PATH=%USERPROFILE%\.local\bin;%PATH%"
)

rem 2. Make a "Start Jupyter" shortcut with the Jupyter logo, if there isn't one here
set "HERE=%~dp0"
set "LAUNCHER=%~f0"
if not exist "Start Jupyter.lnk" (
    powershell -NoProfile -Command "$s = (New-Object -ComObject WScript.Shell).CreateShortcut($env:HERE + 'Start Jupyter.lnk'); $s.TargetPath = $env:LAUNCHER; $s.WorkingDirectory = $env:HERE; $s.IconLocation = $env:HERE + 'images\jupyter_logo.ico'; $s.Save()"
)

rem 3. Install or update the course packages
echo.
echo Installing the course packages...
uv sync
if errorlevel 1 (
    echo.
    echo Something went wrong installing the packages. Scroll up to see the error.
    pause
    exit /b 1
)

rem 4. Open JupyterLab in your browser
echo.
echo Opening Jupyter in your browser. Keep this window open while you work.
echo When you're done, close this window to shut Jupyter down.
echo.
uv run jupyter lab
pause
