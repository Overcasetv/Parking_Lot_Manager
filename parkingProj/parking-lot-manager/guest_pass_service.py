"""
Guest Pass Service - Business logic for temporary guest passes
"""
from database import Database
from models import GuestPass
from typing import List, Optional
from datetime import datetime
import uuid


class GuestPassService:
    """Service layer for guest pass operations"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def create_guest_pass(self, guest_name: str, guest_phone: str, 
                         vehicle_plate: str, vehicle_make: str, vehicle_model: str,
                         valid_from: str, valid_to: str, garage_id: str, 
                         issued_by: str) -> GuestPass:
        """Create a new guest pass"""
        guest_pass = GuestPass(
            id=str(uuid.uuid4()),
            guest_name=guest_name,
            guest_phone=guest_phone,
            vehicle_plate=vehicle_plate.upper(),
            vehicle_make=vehicle_make,
            vehicle_model=vehicle_model,
            valid_from=valid_from,
            valid_to=valid_to,
            garage_id=garage_id,
            issued_by=issued_by,
            status="active",
            created_at=datetime.now().isoformat()
        )
        
        self.db.add_guest_pass(guest_pass.to_dict())
        return guest_pass
    
    def get_guest_pass_by_id(self, pass_id: str) -> Optional[GuestPass]:
        """Get guest pass by ID"""
        pass_dict = self.db.get_guest_pass_by_id(pass_id)
        return GuestPass.from_dict(pass_dict) if pass_dict else None
    
    def get_all_guest_passes(self) -> List[GuestPass]:
        """Get all guest passes"""
        passes_dict = self.db.get_all_guest_passes()
        return [GuestPass.from_dict(p) for p in passes_dict]
    
    def get_active_guest_passes(self) -> List[GuestPass]:
        """Get currently active guest passes"""
        all_passes = self.get_all_guest_passes()
        now = datetime.now()
        
        active_passes = []
        for gpass in all_passes:
            if gpass.status != "active":
                continue
            
            try:
                valid_from = datetime.fromisoformat(gpass.valid_from)
                valid_to = datetime.fromisoformat(gpass.valid_to)
                
                if valid_from <= now <= valid_to:
                    active_passes.append(gpass)
                elif now > valid_to:
                    # Auto-expire
                    self.expire_guest_pass(gpass.id)
            except:
                continue
        
        return active_passes
    
    def is_guest_pass_valid(self, vehicle_plate: str) -> tuple[bool, Optional[GuestPass]]:
        """Check if a vehicle has a valid guest pass"""
        active_passes = self.get_active_guest_passes()
        
        for gpass in active_passes:
            if gpass.vehicle_plate.upper() == vehicle_plate.upper():
                return True, gpass
        
        return False, None
    
    def expire_guest_pass(self, pass_id: str) -> bool:
        """Mark a guest pass as expired"""
        guest_pass = self.get_guest_pass_by_id(pass_id)
        if not guest_pass:
            return False
        
        guest_pass.status = "expired"
        return self.db.update_guest_pass(pass_id, guest_pass.to_dict())
    
    def revoke_guest_pass(self, pass_id: str) -> bool:
        """Revoke a guest pass"""
        guest_pass = self.get_guest_pass_by_id(pass_id)
        if not guest_pass:
            return False
        
        guest_pass.status = "revoked"
        return self.db.update_guest_pass(pass_id, guest_pass.to_dict())
    
    def delete_guest_pass(self, pass_id: str) -> bool:
        """Delete a guest pass"""
        guest_pass = self.get_guest_pass_by_id(pass_id)
        if not guest_pass:
            return False
        
        self.db.delete_guest_pass(pass_id)
        return True
    
    def get_passes_by_issuer(self, client_id: str) -> List[GuestPass]:
        """Get all guest passes issued by a client"""
        all_passes = self.get_all_guest_passes()
        return [p for p in all_passes if p.issued_by == client_id]
