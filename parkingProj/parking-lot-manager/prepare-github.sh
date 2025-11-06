#!/bin/bash

# Parking Lot Manager - GitHub Prep Script
# This script helps prepare the project for sharing on GitHub

echo "🚀 Preparing Parking Lot Manager for GitHub..."
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "❌ Git not initialized. Run this first:"
    echo "   git init"
    exit 1
fi

# Check for sensitive data
echo "🔍 Checking for sensitive data..."

if [ -f parking_lot_db.json ]; then
    echo "⚠️  WARNING: parking_lot_db.json exists and may contain personal data"
    echo "   This file is already in .gitignore and won't be committed"
fi

if [ -d client_documents ]; then
    echo "⚠️  WARNING: client_documents/ exists and may contain personal files"
    echo "   This directory is already in .gitignore and won't be committed"
fi

if [ -d logs ]; then
    echo "⚠️  WARNING: logs/ directory exists"
    echo "   This directory is already in .gitignore and won't be committed"
fi

if [ -f .env ]; then
    echo "⚠️  WARNING: .env file exists"
    echo "   This file is already in .gitignore and won't be committed"
fi

echo ""
echo "✅ Sensitive data check complete"
echo ""

# Show what will be committed
echo "📋 Files ready to commit:"
git status --short

echo ""
echo "📊 Total files to commit:"
git ls-files --others --exclude-standard | wc -l | xargs echo

echo ""
echo "🎯 Next Steps:"
echo ""
echo "1. Review the files above"
echo "2. Add all files:"
echo "   git add ."
echo ""
echo "3. Create initial commit:"
echo "   git commit -m 'Initial commit: Parking Lot Manager v1.0'"
echo ""
echo "4. Create GitHub repository (on github.com)"
echo ""
echo "5. Add remote and push:"
echo "   git remote add origin https://github.com/yourusername/parking-lot-manager.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "✨ Your project will then be live on GitHub!"
