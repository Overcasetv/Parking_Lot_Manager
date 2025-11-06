"""
Vehicle Service - Business logic for vehicle management
"""
from database import Database
from models import Vehicle
from typing import List, Optional
from datetime import datetime
import uuid


class VehicleService:
    """Service layer for vehicle operations"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def add_vehicle(self, client_id: str, plate_number: str, make: str, 
                   model: str, color: str) -> Vehicle:
        """Add a new vehicle for a client"""
        # Check if plate already exists
        existing = self.db.get_vehicle_by_plate(plate_number)
        if existing:
            raise ValueError(f"Vehicle with plate {plate_number} already exists!")
        
        vehicle = Vehicle(
            id=str(uuid.uuid4()),
            client_id=client_id,
            plate_number=plate_number.upper(),
            make=make,
            model=model,
            color=color,
            is_blacklisted=False,
            blacklist_reason=None,
            created_at=datetime.now().isoformat()
        )
        
        self.db.add_vehicle(vehicle.to_dict())
        return vehicle
    
    def get_vehicle_by_id(self, vehicle_id: str) -> Optional[Vehicle]:
        """Get vehicle by ID"""
        vehicle_dict = self.db.get_vehicle_by_id(vehicle_id)
        return Vehicle.from_dict(vehicle_dict) if vehicle_dict else None
    
    def get_vehicle_by_plate(self, plate_number: str) -> Optional[Vehicle]:
        """Get vehicle by plate number"""
        vehicle_dict = self.db.get_vehicle_by_plate(plate_number)
        return Vehicle.from_dict(vehicle_dict) if vehicle_dict else None
    
    def get_vehicles_by_client(self, client_id: str) -> List[Vehicle]:
        """Get all vehicles for a client"""
        vehicles_dict = self.db.get_vehicles_by_client(client_id)
        return [Vehicle.from_dict(v) for v in vehicles_dict]
    
    def get_all_vehicles(self) -> List[Vehicle]:
        """Get all vehicles"""
        vehicles_dict = self.db.get_all_vehicles()
        return [Vehicle.from_dict(v) for v in vehicles_dict]
    
    def get_blacklisted_vehicles(self) -> List[Vehicle]:
        """Get all blacklisted vehicles"""
        all_vehicles = self.get_all_vehicles()
        return [v for v in all_vehicles if v.is_blacklisted]
    
    def update_vehicle(self, vehicle_id: str, plate_number: str, make: str, 
                      model: str, color: str) -> bool:
        """Update vehicle information"""
        vehicle = self.get_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        # Check if new plate conflicts with another vehicle
        if plate_number.upper() != vehicle.plate_number:
            existing = self.db.get_vehicle_by_plate(plate_number)
            if existing and existing["id"] != vehicle_id:
                raise ValueError(f"Plate {plate_number} is already registered!")
        
        vehicle.plate_number = plate_number.upper()
        vehicle.make = make
        vehicle.model = model
        vehicle.color = color
        
        return self.db.update_vehicle(vehicle_id, vehicle.to_dict())
    
    def blacklist_vehicle(self, vehicle_id: str, reason: str) -> bool:
        """Blacklist a vehicle"""
        vehicle = self.get_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        vehicle.is_blacklisted = True
        vehicle.blacklist_reason = reason
        
        return self.db.update_vehicle(vehicle_id, vehicle.to_dict())
    
    def unblacklist_vehicle(self, vehicle_id: str) -> bool:
        """Remove vehicle from blacklist"""
        vehicle = self.get_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        vehicle.is_blacklisted = False
        vehicle.blacklist_reason = None
        
        return self.db.update_vehicle(vehicle_id, vehicle.to_dict())
    
    def delete_vehicle(self, vehicle_id: str) -> bool:
        """Delete a vehicle"""
        vehicle = self.get_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        self.db.delete_vehicle(vehicle_id)
        return True
    
    def is_vehicle_blacklisted(self, plate_number: str) -> tuple[bool, Optional[str]]:
        """Check if a vehicle is blacklisted and return reason"""
        vehicle = self.get_vehicle_by_plate(plate_number)
        if vehicle and vehicle.is_blacklisted:
            return True, vehicle.blacklist_reason
        return False, None
