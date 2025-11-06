# 🐳 Docker Quick Start Guide

## Prerequisites

### macOS
1. Install Docker Desktop:
```bash
brew install --cask docker
```

2. Install XQuartz (for GUI support):
```bash
brew install --cask xquartz
```

3. Configure XQuartz:
   - Start XQuartz
   - Go to Preferences → Security
   - Enable "Allow connections from network clients"
   - Restart XQuartz

4. Allow X11 forwarding:
```bash
xhost + localhost
```

### Linux
1. Install Docker:
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install docker.io docker-compose

# Or use official Docker installation script
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

2. Add your user to docker group:
```bash
sudo usermod -aG docker $USER
newgrp docker
```

3. Enable X11 forwarding:
```bash
xhost +local:docker
```

### Windows
1. Install Docker Desktop for Windows
2. Enable WSL 2
3. For GUI support, install VcXsrv or Xming
4. Configure X server to allow connections

## Quick Start

### Using the Helper Script (Recommended)

```bash
# Make script executable (first time only)
chmod +x docker-helper.sh

# Build the Docker image
./docker-helper.sh build

# Start the application
./docker-helper.sh start

# Or start in background
./docker-helper.sh start-bg

# View logs
./docker-helper.sh logs

# Stop the application
./docker-helper.sh stop

# See all commands
./docker-helper.sh help
```

### Using Docker Compose Directly

```bash
# Build and start
docker-compose up --build

# Start in background
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart
```

## Common Issues & Solutions

### GUI Not Displaying (macOS)

**Problem:** Application starts but window doesn't appear

**Solution:**
```bash
# Check if XQuartz is running
ps aux | grep XQuartz

# Reset X11 permissions
xhost + localhost

# Set DISPLAY variable
export DISPLAY=host.docker.internal:0

# Restart Docker container
docker-compose restart
```

### Permission Denied Errors

**Problem:** Cannot write to volumes

**Solution:**
```bash
# Fix directory permissions
chmod -R 755 logs receipts client_documents

# On Linux, you might need to match user IDs
sudo chown -R $USER:$USER logs receipts client_documents
```

### Port Already in Use

**Problem:** Container fails to start due to port conflict

**Solution:**
```bash
# Find what's using the port
lsof -i :8000  # Replace with your port

# Stop the conflicting service or change port in docker-compose.yml
```

### Database Not Persisting

**Problem:** Data is lost when container stops

**Solution:**
- Ensure volumes are properly mounted in docker-compose.yml
- Check that parking_lot_db.json exists in the project root
- Verify volume mount paths are absolute or relative to docker-compose.yml

### Container Exits Immediately

**Problem:** Container starts then exits right away

**Solution:**
```bash
# Check logs for errors
docker-compose logs

# Run in interactive mode to see errors
docker-compose run --rm parking-manager /bin/bash

# Inside container, try running manually
python3 gui_app.py
```

## Data Management

### Backup Data

```bash
# Using helper script
./docker-helper.sh backup

# Manual backup
mkdir -p backups/$(date +%Y%m%d)
cp parking_lot_db.json backups/$(date +%Y%m%d)/
cp -r logs backups/$(date +%Y%m%d)/
cp -r receipts backups/$(date +%Y%m%d)/
```

### Restore Data

```bash
# Stop container
docker-compose down

# Restore files
cp backups/20241106/parking_lot_db.json .
cp -r backups/20241106/logs .
cp -r backups/20241106/receipts .

# Start container
docker-compose up
```

### Clean Everything

```bash
# Using helper script
./docker-helper.sh clean

# Manual cleanup
docker-compose down -v
docker rmi parking-lot-manager:latest
rm -rf __pycache__ *.pyc
```

## Development Tips

### Access Container Shell

```bash
# Using helper script
./docker-helper.sh shell

# Using docker-compose
docker-compose exec parking-manager /bin/bash

# Using docker directly
docker exec -it parking-lot-manager /bin/bash
```

### View Real-time Logs

```bash
# All logs
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100

# Specific service
docker-compose logs -f parking-manager
```

### Update Application

```bash
# Pull latest code
git pull

# Rebuild image
docker-compose build --no-cache

# Restart with new image
docker-compose up -d
```

### Check Resource Usage

```bash
# Container stats
docker stats parking-lot-manager

# Disk usage
docker system df

# Detailed info
docker inspect parking-lot-manager
```

## Advanced Configuration

### Custom Environment Variables

Create a `.env` file in the project root:
```bash
DISPLAY=:0
PYTHONUNBUFFERED=1
# Add custom variables
```

### Resource Limits

Uncomment resource limits in `docker-compose.yml`:
```yaml
deploy:
  resources:
    limits:
      cpus: '1'
      memory: 512M
```

### Network Configuration

For connecting multiple services:
```yaml
networks:
  parking-network:
    driver: bridge
```

## Production Deployment

### Security Considerations

1. Don't expose unnecessary ports
2. Use secrets for sensitive data
3. Run as non-root user
4. Keep base image updated
5. Scan images for vulnerabilities

### Health Checks

Add health check to docker-compose.yml:
```yaml
healthcheck:
  test: ["CMD", "python3", "-c", "import tkinter"]
  interval: 30s
  timeout: 10s
  retries: 3
```

### Logging

Configure logging driver:
```yaml
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
```

## Getting Help

- Check application logs: `docker-compose logs`
- Check audit logs: `cat logs/audit_*.log`
- Check container status: `docker-compose ps`
- Inspect container: `docker inspect parking-lot-manager`

## Useful Commands Reference

```bash
# Build
docker-compose build [--no-cache]

# Start/Stop
docker-compose up [-d]
docker-compose down [-v]
docker-compose restart

# Logs
docker-compose logs [-f] [--tail=N]

# Execute commands
docker-compose exec parking-manager [command]

# Scale (future)
docker-compose up --scale parking-manager=3

# Update
docker-compose pull
docker-compose up -d

# Clean
docker-compose down
docker system prune -a
```

## Next Steps

1. Build the image: `./docker-helper.sh build`
2. Start the application: `./docker-helper.sh start`
3. Check the dashboard at the GUI
4. Set up regular backups: `./docker-helper.sh backup`
5. Monitor logs: `./docker-helper.sh logs`

For more information, see the main [README.md](README.md)
