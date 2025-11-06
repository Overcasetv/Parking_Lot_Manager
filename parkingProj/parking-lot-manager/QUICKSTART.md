# 🚀 Quick Start Guide

Get the Parking Lot Manager running in under 5 minutes!

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Git

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/parking-lot-manager.git
cd parking-lot-manager
```

### 2. Create Virtual Environment (Recommended)

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python3 gui_app.py
```

That's it! The application will start and create a fresh database automatically.

## First Time Setup

When you first launch the app:

1. **Add a Garage Space**
   - Go to the "Garages" tab
   - Enter a space number and location
   - Click "Add Garage"

2. **Add a Client**
   - Go to the "Clients" tab
   - Fill in client details (name, email, phone)
   - Click "Add New Client"

3. **Create a Subscription**
   - Go to the "Subscriptions" tab
   - Select the client and garage from dropdowns
   - Set dates and amount
   - Click "Create Subscription"

4. **Generate a Receipt**
   - Select a subscription from the list
   - Click "Generate Receipt"
   - Receipt is automatically saved to the client's folder

## Using Docker (Alternative)

If you prefer Docker:

```bash
# Make sure XQuartz is installed (macOS only)
brew install --cask xquartz

# Start XQuartz and allow connections
xhost + localhost

# Run with Docker Compose
docker-compose up
```

See [DOCKER.md](DOCKER.md) for detailed Docker instructions.

## Keyboard Shortcuts

- `Ctrl+E` / `Cmd+E` - Export clients to CSV
- `Ctrl+Q` / `Cmd+Q` - Quit application

## Common Issues

### "tkinter module not found"
Install tkinter:
- **Ubuntu/Debian:** `sudo apt-get install python3-tk`
- **Fedora:** `sudo dnf install python3-tkinter`
- **macOS:** Usually included with Python

### "No module named 'PIL'"
Install Pillow:
```bash
pip install Pillow
```

## Next Steps

- Check out the [README.md](README.md) for full documentation
- Read [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Explore the Docker setup in [DOCKER.md](DOCKER.md)

## Need Help?

Open an issue on GitHub or check existing issues for solutions!

---

Happy parking lot managing! 🚗✨
