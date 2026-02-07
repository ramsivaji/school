# School Management System - PowerShell Setup Script

Write-Host ""
Write-Host "======================================"
Write-Host "School Management System - Setup"
Write-Host "======================================"
Write-Host ""

cd "d:\djangoo\school\school"

Write-Host "[1/4] Making migrations..."
python manage.py makemigrations
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error in makemigrations"
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "[2/4] Applying migrations..."
python manage.py migrate
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error in migrate"
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "[3/4] Creating subjects..."
python manage.py create_subjects
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error in create_subjects"
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "[4/4] Starting server..."
Write-Host ""
Write-Host "======================================"
Write-Host "Setup Complete!"
Write-Host "======================================"
Write-Host ""
Write-Host "Server running on: http://127.0.0.1:8000/"
Write-Host "Admin panel: http://127.0.0.1:8000/admin/"
Write-Host ""
Write-Host "Press Ctrl+C to stop the server"
Write-Host ""

python manage.py runserver
