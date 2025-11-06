#!/bin/bash

# Parking Lot Manager - Docker Helper Script
# Quick commands for Docker operations

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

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

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    print_error "Docker is not installed. Please install Docker first."
    exit 1
fi

# Main menu
case "$1" in
    build)
        print_header "Building Docker Image"
        docker-compose build
        print_success "Image built successfully"
        ;;
    
    start)
        print_header "Starting Parking Lot Manager"
        # For macOS, ensure XQuartz is set up
        if [[ "$OSTYPE" == "darwin"* ]]; then
            echo "Setting up X11 for macOS..."
            xhost + localhost 2>/dev/null || echo "Note: XQuartz may need to be installed and configured"
        fi
        docker-compose up
        ;;
    
    start-bg)
        print_header "Starting Parking Lot Manager (Background)"
        docker-compose up -d
        print_success "Container started in background"
        docker-compose ps
        ;;
    
    stop)
        print_header "Stopping Parking Lot Manager"
        docker-compose down
        print_success "Container stopped"
        ;;
    
    restart)
        print_header "Restarting Parking Lot Manager"
        docker-compose restart
        print_success "Container restarted"
        ;;
    
    logs)
        print_header "Showing Container Logs"
        docker-compose logs -f
        ;;
    
    shell)
        print_header "Opening Shell in Container"
        docker-compose exec parking-manager /bin/bash
        ;;
    
    clean)
        print_header "Cleaning Up Docker Resources"
        docker-compose down -v
        docker rmi parking-lot-manager:latest 2>/dev/null || true
        print_success "Cleaned up Docker resources"
        ;;
    
    status)
        print_header "Container Status"
        docker-compose ps
        ;;
    
    backup)
        print_header "Creating Backup"
        BACKUP_DIR="backups/$(date +%Y%m%d_%H%M%S)"
        mkdir -p "$BACKUP_DIR"
        cp parking_lot_db.json "$BACKUP_DIR/" 2>/dev/null || true
        cp -r logs "$BACKUP_DIR/" 2>/dev/null || true
        cp -r receipts "$BACKUP_DIR/" 2>/dev/null || true
        cp -r client_documents "$BACKUP_DIR/" 2>/dev/null || true
        print_success "Backup created at $BACKUP_DIR"
        ;;
    
    help|*)
        print_header "Parking Lot Manager - Docker Helper"
        echo ""
        echo "Usage: ./docker-helper.sh [command]"
        echo ""
        echo "Commands:"
        echo "  build      - Build the Docker image"
        echo "  start      - Start the application (foreground)"
        echo "  start-bg   - Start the application (background)"
        echo "  stop       - Stop the application"
        echo "  restart    - Restart the application"
        echo "  logs       - Show container logs (follow mode)"
        echo "  shell      - Open a shell in the container"
        echo "  clean      - Remove containers and images"
        echo "  status     - Show container status"
        echo "  backup     - Create a backup of data"
        echo "  help       - Show this help message"
        echo ""
        echo "Examples:"
        echo "  ./docker-helper.sh build"
        echo "  ./docker-helper.sh start"
        echo "  ./docker-helper.sh logs"
        ;;
esac
