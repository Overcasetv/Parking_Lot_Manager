#!/bin/bash

# Simple launcher script for macOS app
# This creates a basic .app bundle manually

set -e

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

function print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

function print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

APP_NAME="Parking Lot Manager"
APP_DIR="dist/${APP_NAME}.app"

# Clean and create directory structure
print_info "Creating app bundle structure..."
rm -rf "$APP_DIR"
mkdir -p "$APP_DIR/Contents/"{MacOS,Resources}

# Create Info.plist
print_info "Creating Info.plist..."
cat > "$APP_DIR/Contents/Info.plist" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>launcher</string>
    <key>CFBundleIconFile</key>
    <string>AppIcon</string>
    <key>CFBundleIdentifier</key>
    <string>com.parkingmanager.app</string>
    <key>CFBundleName</key>
    <string>Parking Lot Manager</string>
    <key>CFBundleDisplayName</key>
    <string>Parking Lot Manager</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleVersion</key>
    <string>1.0.0</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0.0</string>
    <key>LSMinimumSystemVersion</key>
    <string>10.13</string>
    <key>NSHighResolutionCapable</key>
    <true/>
    <key>LSEnvironment</key>
    <dict>
        <key>PYTHONPATH</key>
        <string>__PYTHON_PATH__</string>
    </dict>
</dict>
</plist>
EOF

# Copy icon
if [ -f "app_icon.icns" ]; then
    cp "app_icon.icns" "$APP_DIR/Contents/Resources/AppIcon.icns"
    print_success "Icon added"
fi

# Get the absolute path to the project
PROJECT_PATH=$(pwd)

# Create launcher script
print_info "Creating launcher..."
cat > "$APP_DIR/Contents/MacOS/launcher" << EOF
#!/bin/bash
cd "${PROJECT_PATH}"
/usr/bin/python3 gui_app.py
EOF

chmod +x "$APP_DIR/Contents/MacOS/launcher"

# Sign the app  
print_info "Signing app bundle..."
codesign --force --deep --sign - "$APP_DIR" 2>&1 || true

print_success "App bundle created at: $APP_DIR"

# Test if it works
print_info "Testing app..."
if open "$APP_DIR"; then
    echo ""
    print_success "App launched successfully!"
    echo ""
    echo "You can now:"
    echo "  • Use the app from: $APP_DIR"
    echo "  • Copy to Applications: cp -r '$APP_DIR' /Applications/"
    echo "  • Create an alias on Desktop"
else
    echo "Failed to launch app"
    exit 1
fi
EOF