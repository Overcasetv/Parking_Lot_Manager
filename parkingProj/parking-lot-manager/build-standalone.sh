#!/bin/bash

# Build standalone macOS Application (with code signing workaround)

set -e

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

print_header "Building Standalone Mac App"

# Clean previous builds
print_info "Cleaning previous builds..."
rm -rf build dist
print_success "Cleaned"

# Build the app
print_info "Building application bundle..."

# Try to build without automatic signing
python3 setup.py py2app 2>&1 | while IFS= read -r line; do
    if [[ $line == *"error"* ]] || [[ $line == *"Error"* ]]; then
        echo -e "${RED}$line${NC}"
    elif [[ $line == *"warning"* ]] || [[ $line == *"Warning"* ]]; then
        echo -e "${YELLOW}$line${NC}"
    elif [[ $line == *"Done"* ]] || [[ $line == *"creating"* ]]; then
        echo -e "${GREEN}$line${NC}"
    fi
done

# Check if build succeeded
if [ -d "dist/Parking Lot Manager.app" ]; then
    print_success "App bundle created!"
    
    # Try to self-sign the app
    print_info "Attempting to sign the application..."
    codesign --force --deep --sign - "dist/Parking Lot Manager.app" 2>&1 || \
        print_info "Code signing skipped (not critical for personal use)"
    
    APP_SIZE=$(du -sh "dist/Parking Lot Manager.app" | cut -f1)
    
    print_header "Build Complete!"
    print_success "App: dist/Parking Lot Manager.app"
    print_info "Size: $APP_SIZE"
    
    echo ""
    echo "To use the app:"
    echo "  1. Double-click: dist/Parking Lot Manager.app"
    echo "  2. Or drag to /Applications folder"
    echo "  3. Or run: open 'dist/Parking Lot Manager.app'"
    echo ""
    
    # Launch option
    read -p "Open the app now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        open "dist/Parking Lot Manager.app"
        print_success "App launched!"
    fi
else
    print_error "Build failed - app not created"
    exit 1
fi
