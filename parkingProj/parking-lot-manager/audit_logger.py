"""
Logging and audit trail for the Parking Lot Management System
"""
import logging
from datetime import datetime
from pathlib import Path


class AuditLogger:
    """Audit logging for tracking all system operations"""
    
    def __init__(self, log_dir: str = "logs"):
        """Initialize audit logger"""
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Create logger
        self.logger = logging.getLogger("ParkingLotAudit")
        self.logger.setLevel(logging.INFO)
        
        # File handler - daily log files
        log_file = self.log_dir / f"audit_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def log_client_added(self, client_id: str, name: str):
        """Log client creation"""
        self.logger.info(f"CLIENT_ADDED: ID={client_id}, Name={name}")
    
    def log_client_updated(self, client_id: str):
        """Log client update"""
        self.logger.info(f"CLIENT_UPDATED: ID={client_id}")
    
    def log_client_deleted(self, client_id: str):
        """Log client deletion"""
        self.logger.info(f"CLIENT_DELETED: ID={client_id}")
    
    def log_garage_added(self, garage_id: str, space_number: str):
        """Log garage creation"""
        self.logger.info(f"GARAGE_ADDED: ID={garage_id}, Space={space_number}")
    
    def log_garage_updated(self, garage_id: str):
        """Log garage update"""
        self.logger.info(f"GARAGE_UPDATED: ID={garage_id}")
    
    def log_garage_deleted(self, garage_id: str):
        """Log garage deletion"""
        self.logger.info(f"GARAGE_DELETED: ID={garage_id}")
    
    def log_subscription_created(self, sub_id: str, client_id: str, garage_id: str):
        """Log subscription creation"""
        self.logger.info(f"SUBSCRIPTION_CREATED: ID={sub_id}, Client={client_id}, Garage={garage_id}")
    
    def log_subscription_updated(self, sub_id: str, status: str):
        """Log subscription update"""
        self.logger.info(f"SUBSCRIPTION_UPDATED: ID={sub_id}, Status={status}")
    
    def log_subscription_deleted(self, sub_id: str):
        """Log subscription deletion"""
        self.logger.info(f"SUBSCRIPTION_DELETED: ID={sub_id}")
    
    def log_error(self, operation: str, error: str):
        """Log error"""
        self.logger.error(f"ERROR: Operation={operation}, Error={error}")
    
    def log_export(self, export_type: str, record_count: int):
        """Log data export"""
        self.logger.info(f"DATA_EXPORTED: Type={export_type}, Records={record_count}")
    
    def log_action(self, action: str, details: str):
        """Log generic action"""
        self.logger.info(f"{action}: {details}")
