# Parking Lot Manager - Docker Configuration
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies for tkinter
RUN apt-get update && apt-get install -y \
    python3-tk \
    x11-apps \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY *.py ./
COPY README.md ./

# Create necessary directories
RUN mkdir -p logs receipts client_documents

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:0

# Expose any ports if needed (for future web interface)
# EXPOSE 8000

# Default command - run the GUI application
CMD ["python3", "gui_app.py"]
