"""
Access Log Service - Business logic for vehicle entry/exit tracking
"""
from database import Database
from models import AccessLog
from typing import List, Optional
from datetime import datetime
import uuid


class AccessLogService:
    """Service layer for access log operations"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def log_entry(self, vehicle_id: str, garage_id: str) -> AccessLog:
        """Log vehicle entry"""
        access_log = AccessLog(
            id=str(uuid.uuid4()),
            vehicle_id=vehicle_id,
            garage_id=garage_id,
            entry_time=datetime.now().isoformat(),
            exit_time=None,
            duration_minutes=None,
            created_at=datetime.now().isoformat()
        )
        
        self.db.add_access_log(access_log.to_dict())
        return access_log
    
    def log_exit(self, log_id: str) -> bool:
        """Log vehicle exit and calculate duration"""
        log = self.get_access_log_by_id(log_id)
        if not log or log.exit_time:
            return False
        
        exit_time = datetime.now()
        entry_time = datetime.fromisoformat(log.entry_time)
        duration = int((exit_time - entry_time).total_seconds() / 60)
        
        log.exit_time = exit_time.isoformat()
        log.duration_minutes = duration
        
        return self.db.update_access_log(log_id, log.to_dict())
    
    def get_access_log_by_id(self, log_id: str) -> Optional[AccessLog]:
        """Get access log by ID"""
        log_dict = self.db.get_access_log_by_id(log_id)
        return AccessLog.from_dict(log_dict) if log_dict else None
    
    def get_all_access_logs(self) -> List[AccessLog]:
        """Get all access logs"""
        logs_dict = self.db.get_all_access_logs()
        return [AccessLog.from_dict(log) for log in logs_dict]
    
    def get_logs_by_vehicle(self, vehicle_id: str) -> List[AccessLog]:
        """Get all logs for a vehicle"""
        logs_dict = self.db.get_access_logs_by_vehicle(vehicle_id)
        return [AccessLog.from_dict(log) for log in logs_dict]
    
    def get_active_entries(self) -> List[AccessLog]:
        """Get vehicles currently in the parking (no exit time)"""
        all_logs = self.get_all_access_logs()
        return [log for log in all_logs if log.exit_time is None]
    
    def get_logs_by_date_range(self, start_date: str, end_date: str) -> List[AccessLog]:
        """Get logs within a date range"""
        all_logs = self.get_all_access_logs()
        filtered_logs = []
        
        for log in all_logs:
            try:
                entry_date = datetime.fromisoformat(log.entry_time).date()
                start = datetime.fromisoformat(start_date).date()
                end = datetime.fromisoformat(end_date).date()
                
                if start <= entry_date <= end:
                    filtered_logs.append(log)
            except:
                continue
        
        return filtered_logs
    
    def get_vehicle_duration_stats(self, vehicle_id: str) -> dict:
        """Get parking duration statistics for a vehicle"""
        logs = self.get_logs_by_vehicle(vehicle_id)
        completed_logs = [log for log in logs if log.duration_minutes]
        
        if not completed_logs:
            return {
                "total_visits": 0,
                "avg_duration": 0,
                "total_duration": 0,
                "min_duration": 0,
                "max_duration": 0
            }
        
        durations = [log.duration_minutes for log in completed_logs]
        
        return {
            "total_visits": len(completed_logs),
            "avg_duration": sum(durations) / len(durations),
            "total_duration": sum(durations),
            "min_duration": min(durations),
            "max_duration": max(durations)
        }
