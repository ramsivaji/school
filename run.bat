@echo off
REM School Management System - Setup Script

echo.
echo ======================================
echo School Management System - Setup
echo ======================================
echo.

cd d:\djangoo\school\school

echo [1/4] Making migrations...
python manage.py makemigrations
if errorlevel 1 (
    echo Error in makemigrations
    pause
    exit /b 1
)

echo.
echo [2/4] Applying migrations...
python manage.py migrate
if errorlevel 1 (
    echo Error in migrate
    pause
    exit /b 1
)

echo.
echo [3/4] Creating subjects...
python manage.py create_subjects
if errorlevel 1 (
    echo Error in create_subjects
    pause
    exit /b 1
)

echo.
echo [4/4] Starting server...
echo.
echo ======================================
echo Setup Complete!
echo ======================================
echo.
echo Server running on: http://127.0.0.1:8000/
echo Admin panel: http://127.0.0.1:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver
