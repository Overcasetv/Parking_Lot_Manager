"""
Service layer for managing garage spaces
"""
import uuid
from typing import List, Optional
from models import Garage
from database import Database


class GarageService:
    """Garage management service"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def add_garage(self, space_number: str, location: str, size: str, name: str = "Unnamed Garage") -> Garage:
        """Add a new garage space"""
        garage = Garage(
            id=str(uuid.uuid4()),
            space_number=space_number,
            location=location,
            size=size,
            is_occupied=False,
            name=name,
            client_id=None,
            client_name=None,
            occupied_spots=[]
        )
        self.db.add_garage(garage.to_dict())
        return garage
    
    def get_all_garages(self) -> List[Garage]:
        """Get all garage spaces"""
        return [Garage.from_dict(g) for g in self.db.get_all_garages()]
    
    def get_garage_by_id(self, garage_id: str) -> Optional[Garage]:
        """Get a garage by ID"""
        garage_dict = self.db.get_garage_by_id(garage_id)
        return Garage.from_dict(garage_dict) if garage_dict else None
    
    def update_garage(self, garage_id: str, space_number: str = None, location: str = None, 
                     size: str = None, name: str = None, is_occupied: bool = None, 
                     client_id: str = None, client_name: str = None) -> bool:
        """Update a garage space"""
        garage_dict = self.db.get_garage_by_id(garage_id)
        if not garage_dict:
            return False
        
        if space_number is not None:
            garage_dict["space_number"] = space_number
        if location is not None:
            garage_dict["location"] = location
        if size is not None:
            garage_dict["size"] = size
        if name is not None:
            garage_dict["name"] = name
        if is_occupied is not None:
            garage_dict["is_occupied"] = is_occupied
        if client_id is not None:
            garage_dict["client_id"] = client_id
        if client_name is not None:
            garage_dict["client_name"] = client_name
        
        return self.db.update_garage(garage_id, garage_dict)
    
    def delete_garage(self, garage_id: str) -> bool:
        """Delete a garage space"""
        garage = self.db.get_garage_by_id(garage_id)
        if not garage:
            return False
        
        # Check if garage has active subscriptions
        subscriptions = self.db.get_subscriptions_by_garage(garage_id)
        if subscriptions:
            print(f"Warning: Garage has {len(subscriptions)} active subscription(s)")
            return False
        
        self.db.delete_garage(garage_id)
        return True
    
    def list_garages(self):
        """List all garage spaces in a formatted way"""
        garages = self.get_all_garages()
        if not garages:
            print("No garage spaces found.")
            return
        
        print("\n" + "="*120)
        print(f"{'ID':<38} {'Name':<20} {'Space #':<10} {'Location':<15} {'Size':<10} {'Status':<10} {'Client':<20}")
        print("="*120)
        for garage in garages:
            occupied = "Occupied" if garage.is_occupied else "Available"
            client_name = garage.client_name if garage.client_name else "N/A"
            print(f"{garage.id:<38} {garage.name:<20} {garage.space_number:<10} {garage.location:<15} {garage.size:<10} {occupied:<10} {client_name:<20}")
        print("="*120 + "\n")
