#!/bin/bash

LOG="/tmp/parking-lot-manager.log"
exec 2>>"$LOG"
date >> "$LOG"
echo "=== Starting Parking Lot Manager ===" >> "$LOG"

# The project is ONE level up from dist/
APP_PATH="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
echo "Script location: $APP_PATH" >> "$LOG"

# Go to project root (3 levels up from MacOS, then up from dist)
PROJECT_DIR="/Users/reggiedefariasjr./Documents/parkingProj/parking-lot-manager"

cd "$PROJECT_DIR" || {
    echo "ERROR: Cannot cd to $PROJECT_DIR" >> "$LOG"
    exit 1
}

echo "Working from: $(pwd)" >> "$LOG"
echo "Contents: $(ls -la gui_app.py 2>&1)" >> "$LOG"

# Use the symlinked python from py2app
PYTHON="$APP_PATH/python"
if [ -L "$PYTHON" ]; then
    PYTHON_REAL=$(readlink "$PYTHON")
    echo "Using Python: $PYTHON_REAL" >> "$LOG"
    "$PYTHON" gui_app.py >> "$LOG" 2>&1 &
else
    echo "Using system Python" >> "$LOG"
    /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 gui_app.py >> "$LOG" 2>&1 &
fi

echo "Launched with PID: $!" >> "$LOG"
