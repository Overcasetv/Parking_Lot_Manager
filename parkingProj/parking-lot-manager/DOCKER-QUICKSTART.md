# 🚀 Docker Quick Reference

## ⚡ Quick Start (3 Steps)

```bash
# 1. Build the image
./docker-helper.sh build

# 2. Start the application
./docker-helper.sh start

# 3. Done! GUI should appear
```

## 🎯 Most Common Commands

| Command | Description |
|---------|-------------|
| `./docker-helper.sh start` | Start application (foreground) |
| `./docker-helper.sh start-bg` | Start application (background) |
| `./docker-helper.sh stop` | Stop application |
| `./docker-helper.sh logs` | View logs (live) |
| `./docker-helper.sh status` | Check if running |
| `./docker-helper.sh backup` | Backup all data |

## 🐳 Direct Docker Commands

```bash
# Build
docker-compose build

# Start
docker-compose up

# Start in background
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Check status
docker-compose ps
```

## 🍎 macOS Setup (One-Time)

```bash
# 1. Install XQuartz
brew install --cask xquartz

# 2. Start XQuartz and enable network clients in Preferences → Security

# 3. Allow connections
xhost + localhost

# 4. You're ready!
./docker-helper.sh start
```

## 🐧 Linux Setup (One-Time)

```bash
# 1. Install Docker
sudo apt-get install docker.io docker-compose

# 2. Add user to docker group
sudo usermod -aG docker $USER
newgrp docker

# 3. Allow X11
xhost +local:docker

# 4. You're ready!
./docker-helper.sh start
```

## 🔧 Troubleshooting

### GUI Not Showing (macOS)
```bash
xhost + localhost
export DISPLAY=host.docker.internal:0
docker-compose restart
```

### GUI Not Showing (Linux)
```bash
xhost +local:docker
export DISPLAY=:0
docker-compose restart
```

### Container Won't Start
```bash
# Check logs
docker-compose logs

# Check if ports are in use
docker-compose ps
```

### Data Not Persisting
```bash
# Ensure volumes exist
ls -la parking_lot_db.json logs receipts

# Recreate if needed
mkdir -p logs receipts client_documents
touch parking_lot_db.json
```

## 📁 File Locations

| File | Purpose |
|------|---------|
| `Dockerfile` | Container build instructions |
| `docker-compose.yml` | Service configuration |
| `.dockerignore` | Files to exclude from build |
| `docker-helper.sh` | Quick command helper |
| `.env` | Environment variables |
| `DOCKER.md` | Comprehensive guide |

## 🎓 Learning Path

1. **Beginner**: Use `docker-helper.sh` for everything
2. **Intermediate**: Learn `docker-compose` commands
3. **Advanced**: Read `DOCKER.md` for customization

## 📚 More Help

- Full guide: `DOCKER.md`
- Application help: `README.md`
- Helper commands: `./docker-helper.sh help`

## ⚠️ Important Notes

- Data is stored in mounted volumes (persists between restarts)
- Always backup before major changes: `./docker-helper.sh backup`
- XQuartz is required for GUI on macOS
- X11 forwarding is required for GUI on Linux

## 🎉 That's It!

You're ready to run the Parking Lot Manager in Docker!

```bash
./docker-helper.sh build
./docker-helper.sh start
```
