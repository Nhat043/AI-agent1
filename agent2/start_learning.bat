@echo off
REM Start ADK Learning Project - Windows

echo 🚀 Starting ADK Patterns Learning Project
echo ==========================================

REM Check if ADK is installed
where adk >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ ADK not found. Please install Google ADK first.
    echo    Visit: https://github.com/google/adk-python
    pause
    exit /b 1
)

REM Navigate to project directory
cd /d "%~dp0"

echo 📁 Project directory: %cd%
echo.

REM Start ADK web interface
echo 🌐 Starting ADK web interface...
echo    Access at: http://localhost:8080
echo.
echo Available agents:
echo   - adk_patterns_agent (Main learning agent)
echo   - research_agent (Sub-agents)
echo   - data_processor (Sequences)
echo   - batch_processor (Loops)
echo   - parallel_searcher (Parallel)
echo   - complex_workflow (Combined)
echo.

REM Start ADK web interface
adk web agents
