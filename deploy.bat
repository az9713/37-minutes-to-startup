@echo off
echo ============================================
echo  Ultimate Life Organization Bundle
echo  Deployment Script for Windows
echo ============================================
echo.

REM Check if npx is available
where npx >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo ERROR: Node.js is not installed or npx is not available.
    echo Please install Node.js from https://nodejs.org
    echo.
    pause
    exit /b 1
)

REM Navigate to startup directory
cd /d "%~dp0"

echo Step 1: Creating product ZIP file...
echo.

REM Create ZIP of products folder
if exist "products.zip" del "products.zip"
powershell -command "Compress-Archive -Path 'products\*' -DestinationPath 'products.zip' -Force"

if %ERRORLEVEL% neq 0 (
    echo ERROR: Failed to create products.zip
    pause
    exit /b 1
)
echo Products ZIP created successfully!
echo.

echo Step 2: Deploying website to Netlify...
echo.

REM Check if netlify-cli is installed globally
where netlify >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Netlify CLI not found. Installing...
    call npm install -g netlify-cli
)

REM Deploy to Netlify
cd website
call npx netlify deploy --prod --dir=.

if %ERRORLEVEL% neq 0 (
    echo.
    echo NOTE: If this is your first time deploying:
    echo 1. Run: npx netlify login
    echo 2. Run this script again
    echo.
    echo Alternatively, you can drag and drop the 'website' folder
    echo to https://app.netlify.com/drop for instant deployment.
    echo.
) else (
    echo.
    echo ============================================
    echo  DEPLOYMENT SUCCESSFUL!
    echo ============================================
    echo.
    echo Your site is now live!
    echo.
)

cd ..

echo.
echo ============================================
echo  NEXT STEPS
echo ============================================
echo.
echo 1. If you haven't already, create a Gumroad account
echo 2. Upload 'products.zip' to Gumroad as a new product
echo 3. Set the price to $39
echo 4. Copy the product ID from the Gumroad URL
echo 5. Update config.json with your product ID
echo 6. Update website/js/checkout.js with the same ID
echo 7. Run this script again to update the live site
echo.

pause
