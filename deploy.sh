#!/bin/bash

echo "============================================"
echo " Ultimate Life Organization Bundle"
echo " Deployment Script for Mac/Linux"
echo "============================================"
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

# Check if npx is available
if ! command -v npx &> /dev/null; then
    echo "ERROR: Node.js is not installed or npx is not available."
    echo "Please install Node.js from https://nodejs.org"
    exit 1
fi

echo "Step 1: Creating product ZIP file..."
echo ""

# Create ZIP of products folder
if [ -f "products.zip" ]; then
    rm products.zip
fi

cd products
zip -r ../products.zip . -x "*.DS_Store"
cd ..

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create products.zip"
    exit 1
fi
echo "Products ZIP created successfully!"
echo ""

echo "Step 2: Deploying website to Netlify..."
echo ""

# Check if netlify-cli is installed
if ! command -v netlify &> /dev/null; then
    echo "Netlify CLI not found. Installing..."
    npm install -g netlify-cli
fi

# Deploy to Netlify
cd website
npx netlify deploy --prod --dir=.

if [ $? -ne 0 ]; then
    echo ""
    echo "NOTE: If this is your first time deploying:"
    echo "1. Run: npx netlify login"
    echo "2. Run this script again"
    echo ""
    echo "Alternatively, you can drag and drop the 'website' folder"
    echo "to https://app.netlify.com/drop for instant deployment."
    echo ""
else
    echo ""
    echo "============================================"
    echo " DEPLOYMENT SUCCESSFUL!"
    echo "============================================"
    echo ""
    echo "Your site is now live!"
    echo ""
fi

cd ..

echo ""
echo "============================================"
echo " NEXT STEPS"
echo "============================================"
echo ""
echo "1. If you haven't already, create a Gumroad account"
echo "2. Upload 'products.zip' to Gumroad as a new product"
echo "3. Set the price to \$39"
echo "4. Copy the product ID from the Gumroad URL"
echo "5. Update config.json with your product ID"
echo "6. Update website/js/checkout.js with the same ID"
echo "7. Run this script again to update the live site"
echo ""
