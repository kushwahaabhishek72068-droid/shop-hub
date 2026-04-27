@echo off
echo Checking PostgreSQL service status...
sc query postgresql-x64-15 | find "RUNNING"
if %errorlevel%==1 (
    echo PostgreSQL is not running. Starting...
    net start postgresql-x64-15
    echo PostgreSQL started successfully!
) else (
    echo PostgreSQL is already running.
)
echo.
echo Database connection details:
echo Host: localhost
echo Database: ecommerce_db
echo User: postgres
echo Password: root
echo.
pause