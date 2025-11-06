"""
Waitlist Service - Business logic for parking space waitlist
"""
from database import Database
from models import WaitlistEntry
from typing import List, Optional
from datetime import datetime
import uuid


class WaitlistService:
    """Service layer for waitlist operations"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def add_to_waitlist(self, client_id: str, garage_id: str, 
                       priority: str = "medium", notes: str = None) -> WaitlistEntry:
        """Add a client to the waitlist"""
        # Check if client is already on waitlist for this garage
        existing = self.get_waitlist_by_garage(garage_id)
        for entry in existing:
            if entry.client_id == client_id and entry.status == "waiting":
                raise ValueError("Client is already on the waitlist for this garage!")
        
        entry = WaitlistEntry(
            id=str(uuid.uuid4()),
            client_id=client_id,
            garage_id=garage_id,
            requested_date=datetime.now().isoformat(),
            priority=priority,
            status="waiting",
            notes=notes,
            created_at=datetime.now().isoformat()
        )
        
        self.db.add_waitlist_entry(entry.to_dict())
        return entry
    
    def get_waitlist_entry_by_id(self, entry_id: str) -> Optional[WaitlistEntry]:
        """Get waitlist entry by ID"""
        entry_dict = self.db.get_waitlist_entry_by_id(entry_id)
        return WaitlistEntry.from_dict(entry_dict) if entry_dict else None
    
    def get_all_waitlist_entries(self) -> List[WaitlistEntry]:
        """Get all waitlist entries"""
        entries_dict = self.db.get_all_waitlist_entries()
        return [WaitlistEntry.from_dict(e) for e in entries_dict]
    
    def get_waitlist_by_garage(self, garage_id: str) -> List[WaitlistEntry]:
        """Get all waitlist entries for a garage, sorted by priority and date"""
        entries_dict = self.db.get_waitlist_by_garage(garage_id)
        entries = [WaitlistEntry.from_dict(e) for e in entries_dict]
        
        # Filter only waiting entries
        waiting_entries = [e for e in entries if e.status == "waiting"]
        
        # Sort by priority (high > medium > low) and then by date
        priority_order = {"high": 0, "medium": 1, "low": 2}
        
        return sorted(waiting_entries, 
                     key=lambda x: (priority_order.get(x.priority, 99), x.requested_date))
    
    def get_next_in_waitlist(self, garage_id: str) -> Optional[WaitlistEntry]:
        """Get the next person in line for a garage"""
        waitlist = self.get_waitlist_by_garage(garage_id)
        return waitlist[0] if waitlist else None
    
    def notify_waitlist_entry(self, entry_id: str) -> bool:
        """Mark waitlist entry as notified"""
        entry = self.get_waitlist_entry_by_id(entry_id)
        if not entry:
            return False
        
        entry.status = "notified"
        return self.db.update_waitlist_entry(entry_id, entry.to_dict())
    
    def assign_from_waitlist(self, entry_id: str) -> bool:
        """Mark waitlist entry as assigned"""
        entry = self.get_waitlist_entry_by_id(entry_id)
        if not entry:
            return False
        
        entry.status = "assigned"
        return self.db.update_waitlist_entry(entry_id, entry.to_dict())
    
    def cancel_waitlist_entry(self, entry_id: str) -> bool:
        """Cancel a waitlist entry"""
        entry = self.get_waitlist_entry_by_id(entry_id)
        if not entry:
            return False
        
        entry.status = "cancelled"
        return self.db.update_waitlist_entry(entry_id, entry.to_dict())
    
    def update_priority(self, entry_id: str, new_priority: str) -> bool:
        """Update the priority of a waitlist entry"""
        entry = self.get_waitlist_entry_by_id(entry_id)
        if not entry:
            return False
        
        entry.priority = new_priority
        return self.db.update_waitlist_entry(entry_id, entry.to_dict())
    
    def delete_waitlist_entry(self, entry_id: str) -> bool:
        """Delete a waitlist entry"""
        entry = self.get_waitlist_entry_by_id(entry_id)
        if not entry:
            return False
        
        self.db.delete_waitlist_entry(entry_id)
        return True
    
    def get_client_waitlist_position(self, client_id: str, garage_id: str) -> Optional[int]:
        """Get client's position in waitlist for a garage (1-indexed)"""
        waitlist = self.get_waitlist_by_garage(garage_id)
        
        for i, entry in enumerate(waitlist, 1):
            if entry.client_id == client_id:
                return i
        
        return None
