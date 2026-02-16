@echo off
REM Script to install and run Azurite for Task 3

REM Check if Azurite is installed
where azurite >nul 2>nul
if %errorlevel% neq 0 (
    echo Azurite not found. Installing via npm...
    npm install -g azurite
)

REM Start Azurite
echo Starting Azurite...
azurite --silent --location ./azurite-data --debug ./azurite-debug.log
