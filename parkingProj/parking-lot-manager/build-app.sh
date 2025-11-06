#!/bin/bash

# Build macOS Application Bundle
# This script creates a standalone .app for macOS

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

function print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}================================${NC}"
}

function print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

function print_error() {
    echo -e "${RED}✗ $1${NC}"
}

function print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

print_header "Parking Lot Manager - macOS App Builder"

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    print_error "This script only works on macOS"
    exit 1
fi

# Clean previous builds
print_info "Cleaning previous builds..."
rm -rf build dist
print_success "Cleaned build directories"

# Check if icon exists, create if not
if [ ! -f "app_icon.icns" ]; then
    print_info "App icon not found, creating..."
    if [ -f "app_icon.png" ]; then
        mkdir -p app_icon.iconset
        sips -z 16 16 app_icon.png --out app_icon.iconset/icon_16x16.png > /dev/null
        sips -z 32 32 app_icon.png --out app_icon.iconset/icon_16x16@2x.png > /dev/null
        sips -z 32 32 app_icon.png --out app_icon.iconset/icon_32x32.png > /dev/null
        sips -z 64 64 app_icon.png --out app_icon.iconset/icon_32x32@2x.png > /dev/null
        sips -z 128 128 app_icon.png --out app_icon.iconset/icon_128x128.png > /dev/null
        sips -z 256 256 app_icon.png --out app_icon.iconset/icon_128x128@2x.png > /dev/null
        sips -z 256 256 app_icon.png --out app_icon.iconset/icon_256x256.png > /dev/null
        sips -z 512 512 app_icon.png --out app_icon.iconset/icon_256x256@2x.png > /dev/null
        sips -z 512 512 app_icon.png --out app_icon.iconset/icon_512x512.png > /dev/null
        sips -z 1024 1024 app_icon.png --out app_icon.iconset/icon_512x512@2x.png > /dev/null
        iconutil -c icns app_icon.iconset
        rm -rf app_icon.iconset
        print_success "Created app icon"
    else
        print_info "No icon found, will use default"
    fi
fi

# Build the app
print_header "Building macOS Application"
python3 setup.py py2app

if [ $? -eq 0 ]; then
    print_success "Build completed successfully!"
    
    # Show app location
    APP_PATH="dist/Parking Lot Manager.app"
    if [ -d "$APP_PATH" ]; then
        print_header "Application Ready"
        print_success "App location: $APP_PATH"
        
        # Get app size
        APP_SIZE=$(du -sh "$APP_PATH" | cut -f1)
        print_info "App size: $APP_SIZE"
        
        echo ""
        echo "You can now:"
        echo "  1. Double-click: dist/Parking Lot Manager.app"
        echo "  2. Or drag it to /Applications"
        echo "  3. Or run: open \"$APP_PATH\""
        echo ""
        
        # Ask if user wants to open the app
        read -p "Open the app now? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            open "$APP_PATH"
            print_success "App launched!"
        fi
    else
        print_error "App was not created"
        exit 1
    fi
else
    print_error "Build failed"
    exit 1
fi

# Cleanup option
echo ""
read -p "Clean build files to save space? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    rm -rf build
    print_success "Cleaned build directory"
fi

print_header "Build Complete!"
echo ""
echo "To create a DMG for distribution:"
echo "  1. Install: brew install create-dmg"
echo "  2. Run: ./create-dmg.sh"
