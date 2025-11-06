````markdown
<div align="center">
  <img src="app_logo.png" alt="Parking Lot Manager Logo" width="200" height="200">
  
  # 🚗 Parking Lot Management System
  
  A professional parking lot management application with a modern cyberpunk-themed GUI built with Python and Tkinter.
</div>

## Features

### Core Functionality
- **Client Management** - Add, update, and manage client information
- **Garage Space Management** - Track parking spaces and availability
- **Subscription Management** - Handle parking subscriptions with payment tracking
- **Document Management** - Upload and manage client documents
- **Receipt Generation** - Automatically generate and save receipts
- **Payment Reminders** - Generate friendly payment reminder emails
- **Audit Logging** - Track all system actions and changes
- **Data Export** - Export data to CSV for reporting

### Professional Features
- Cyberpunk-themed modern UI with neon accent colors
- Input validation for all forms
- Dashboard with real-time statistics
- Clickable stat cards for quick navigation
- File upload and management system
- Automated receipt generation with PDF export
- Comprehensive audit logging

## Requirements

- Python 3.7+
- tkinter (usually included with Python)
- See `requirements.txt` for additional dependencies

## Installation

### Standard Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd parking-lot-manager
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python3 gui_app.py
```

### Docker Installation

#### Prerequisites
- Docker installed on your system
- Docker Compose (optional but recommended)
- X11 server (for GUI on macOS/Linux)

#### macOS Setup
1. Install XQuartz:
```bash
brew install --cask xquartz
```

2. Start XQuartz and enable "Allow connections from network clients" in preferences

3. Allow local connections:
```bash
xhost + localhost
```

#### Building and Running with Docker

**Using Docker Compose (Recommended):**
```bash
# Build the image
docker-compose build

# Run the container
docker-compose up

# Run in detached mode
docker-compose up -d

# Stop the container
docker-compose down
```

**Using Docker directly:**
```bash
# Build the image
docker build -t parking-lot-manager .

# Run the container (macOS/Linux)
docker run -it --rm \
  -e DISPLAY=host.docker.internal:0 \
  -v $(pwd)/parking_lot_db.json:/app/parking_lot_db.json \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/receipts:/app/receipts \
  -v $(pwd)/client_documents:/app/client_documents \
  parking-lot-manager

# Run on Linux with X11
docker run -it --rm \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v $(pwd)/parking_lot_db.json:/app/parking_lot_db.json \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/receipts:/app/receipts \
  -v $(pwd)/client_documents:/app/client_documents \
  parking-lot-manager
```

#### Docker Volume Persistence
The following directories are mounted as volumes to persist data:
- `parking_lot_db.json` - Application database
- `logs/` - Audit and application logs
- `receipts/` - Generated receipts
- `client_documents/` - Uploaded client documents

## Project Structure

```
parking-lot-manager/
├── gui_app.py              # Main GUI application
├── main.py                 # CLI interface (alternative)
├── database.py             # Database operations
├── models.py               # Data models
├── client_service.py       # Client business logic
├── garage_service.py       # Garage business logic
├── subscription_service.py # Subscription business logic
├── vehicle_service.py      # Vehicle management (backend)
├── access_log_service.py   # Access logging (backend)
├── guest_pass_service.py   # Guest pass management (backend)
├── waitlist_service.py     # Waitlist management (backend)
├── validators.py           # Input validation
├── audit_logger.py         # Audit logging system
├── data_exporter.py        # Data export functionality
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker Compose configuration
├── .dockerignore          # Docker ignore patterns
└── .gitignore             # Git ignore patterns
```

## Usage

### Adding a Client
1. Navigate to the "Clients" tab
2. Fill in the client information (name, email, phone, address)
3. Click "Add Client"

### Managing Garage Spaces
1. Navigate to the "Garages" tab
2. Enter space number and location
3. Click "Add Garage" to create a new space

### Creating Subscriptions
1. Navigate to the "Subscriptions" tab
2. Select a client and garage from the dropdowns
3. Set start and end dates
4. Enter the subscription amount
5. Select payment status
6. Click "Create Subscription"

### Generating Receipts
1. Select a subscription from the list
2. Click "Generate Receipt"
3. Receipt will be displayed and automatically saved to `receipts/` directory

### Payment Reminders
1. Select a subscription with pending payment
2. Click "Payment Reminder"
3. Email template will be displayed with copy functionality

## Dashboard Stats

The dashboard provides real-time statistics:
- Total Clients
- Total Garage Spaces
- Available Spaces
- Active Subscriptions
- Paid Subscriptions
- Pending Payments (clickable - shows pending subscriptions)
- Ending Soon (clickable - shows subscriptions ending in ≤2 days)

## Data Export

Export functionality includes:
- Client list (CSV)
- Garage spaces (CSV)
- Subscriptions (CSV)
- Revenue reports (CSV)

Access exports from the Dashboard's export buttons.

## Audit Logging

All system actions are logged in the `logs/` directory with timestamps:
- Client additions/updates
- Garage additions/updates
- Subscription creations
- Document uploads
- Data exports
- Errors and exceptions

## Troubleshooting

### Docker GUI Issues on macOS
If the GUI doesn't display:
1. Ensure XQuartz is running
2. Check X11 forwarding is enabled
3. Run `xhost + localhost` again
4. Verify DISPLAY environment variable: `echo $DISPLAY`

### Database Issues
If the database becomes corrupted:
1. Stop the application
2. Backup `parking_lot_db.json`
3. Delete `parking_lot_db.json`
4. Restart the application (will create a fresh database)

### Permission Issues
If you encounter permission errors with volumes:
```bash
chmod -R 755 logs receipts client_documents
```

## Development

### Backend Services Available
The application includes backend services for future features:
- Vehicle management with blacklist
- Access log tracking (entry/exit)
- Guest pass system
- Waitlist management

These services are implemented but not currently integrated into the GUI.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## Screenshots

### Dashboard
The main dashboard provides an overview of all parking lot operations with real-time statistics.

### Client Management
Easily add, update, and manage client information with built-in validation.

### Subscription Management
Track parking subscriptions, payments, and generate receipts automatically.

## Support

- 🐛 **Found a bug?** Open an [issue](https://github.com/yourusername/parking-lot-manager/issues)
- 💡 **Have a feature idea?** Open an [issue](https://github.com/yourusername/parking-lot-manager/issues)
- 📧 **Questions?** Start a [discussion](https://github.com/yourusername/parking-lot-manager/discussions)

## Acknowledgments

Built with:
- Python 3
- Tkinter for GUI
- JSON-based data storage
- Docker for containerization

---

<div align="center">
  Made with ❤️ for parking lot management
</div>
