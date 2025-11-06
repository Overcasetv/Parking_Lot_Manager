"""
JSON Database handler for the Parking Lot Management System
"""
import json
import os
from typing import List, Dict, Any, Optional


class Database:
    """Simple JSON file-based database"""
    
    def __init__(self, db_file: str = "parking_lot_db.json"):
        self.db_file = db_file
        self.data = self._load()
    
    def _load(self) -> Dict[str, List[Dict[str, Any]]]:
        """Load data from JSON file"""
        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return self._init_structure()
        return self._init_structure()
    
    def _init_structure(self) -> Dict[str, List[Dict[str, Any]]]:
        """Initialize empty database structure"""
        return {
            "clients": [],
            "garages": [],
            "subscriptions": [],
            "vehicles": [],
            "access_logs": [],
            "guest_passes": [],
            "waitlist": []
        }
    
    def save(self):
        """Save data to JSON file"""
        with open(self.db_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    # Client operations
    def add_client(self, client_dict: Dict[str, Any]):
        """Add a new client"""
        self.data["clients"].append(client_dict)
        self.save()
    
    def get_all_clients(self) -> List[Dict[str, Any]]:
        """Get all clients"""
        return self.data["clients"]
    
    def get_client_by_id(self, client_id: str) -> Optional[Dict[str, Any]]:
        """Get a client by ID"""
        for client in self.data["clients"]:
            if client["id"] == client_id:
                return client
        return None
    
    def update_client(self, client_id: str, updated_client: Dict[str, Any]):
        """Update a client"""
        for i, client in enumerate(self.data["clients"]):
            if client["id"] == client_id:
                self.data["clients"][i] = updated_client
                self.save()
                return True
        return False
    
    def delete_client(self, client_id: str):
        """Delete a client"""
        self.data["clients"] = [c for c in self.data["clients"] if c["id"] != client_id]
        self.save()
    
    # Garage operations
    def add_garage(self, garage_dict: Dict[str, Any]):
        """Add a new garage space"""
        self.data["garages"].append(garage_dict)
        self.save()
    
    def get_all_garages(self) -> List[Dict[str, Any]]:
        """Get all garage spaces"""
        return self.data["garages"]
    
    def get_garage_by_id(self, garage_id: str) -> Optional[Dict[str, Any]]:
        """Get a garage by ID"""
        for garage in self.data["garages"]:
            if garage["id"] == garage_id:
                return garage
        return None
    
    def update_garage(self, garage_id: str, updated_garage: Dict[str, Any]):
        """Update a garage space"""
        for i, garage in enumerate(self.data["garages"]):
            if garage["id"] == garage_id:
                self.data["garages"][i] = updated_garage
                self.save()
                return True
        return False
    
    def delete_garage(self, garage_id: str):
        """Delete a garage space"""
        self.data["garages"] = [g for g in self.data["garages"] if g["id"] != garage_id]
        self.save()
    
    # Subscription operations
    def add_subscription(self, subscription_dict: Dict[str, Any]):
        """Add a new subscription"""
        self.data["subscriptions"].append(subscription_dict)
        self.save()
    
    def get_all_subscriptions(self) -> List[Dict[str, Any]]:
        """Get all subscriptions"""
        return self.data["subscriptions"]
    
    def get_subscription_by_id(self, subscription_id: str) -> Optional[Dict[str, Any]]:
        """Get a subscription by ID"""
        for subscription in self.data["subscriptions"]:
            if subscription["id"] == subscription_id:
                return subscription
        return None
    
    def update_subscription(self, subscription_id: str, updated_subscription: Dict[str, Any]):
        """Update a subscription"""
        for i, subscription in enumerate(self.data["subscriptions"]):
            if subscription["id"] == subscription_id:
                self.data["subscriptions"][i] = updated_subscription
                self.save()
                return True
        return False
    
    def delete_subscription(self, subscription_id: str):
        """Delete a subscription"""
        self.data["subscriptions"] = [s for s in self.data["subscriptions"] if s["id"] != subscription_id]
        self.save()
    
    def get_subscriptions_by_client(self, client_id: str) -> List[Dict[str, Any]]:
        """Get all subscriptions for a specific client"""
        return [s for s in self.data["subscriptions"] if s["client_id"] == client_id]
    
    def get_subscriptions_by_garage(self, garage_id: str) -> List[Dict[str, Any]]:
        """Get all subscriptions for a specific garage"""
        return [s for s in self.data["subscriptions"] if s["garage_id"] == garage_id]
    
    # Vehicle operations
    def add_vehicle(self, vehicle_dict: Dict[str, Any]):
        """Add a new vehicle"""
        if "vehicles" not in self.data:
            self.data["vehicles"] = []
        self.data["vehicles"].append(vehicle_dict)
        self.save()
    
    def get_all_vehicles(self) -> List[Dict[str, Any]]:
        """Get all vehicles"""
        return self.data.get("vehicles", [])
    
    def get_vehicle_by_id(self, vehicle_id: str) -> Optional[Dict[str, Any]]:
        """Get a vehicle by ID"""
        for vehicle in self.data.get("vehicles", []):
            if vehicle["id"] == vehicle_id:
                return vehicle
        return None
    
    def get_vehicles_by_client(self, client_id: str) -> List[Dict[str, Any]]:
        """Get all vehicles for a client"""
        return [v for v in self.data.get("vehicles", []) if v["client_id"] == client_id]
    
    def get_vehicle_by_plate(self, plate_number: str) -> Optional[Dict[str, Any]]:
        """Get a vehicle by plate number"""
        for vehicle in self.data.get("vehicles", []):
            if vehicle["plate_number"].upper() == plate_number.upper():
                return vehicle
        return None
    
    def update_vehicle(self, vehicle_id: str, updated_vehicle: Dict[str, Any]):
        """Update a vehicle"""
        for i, vehicle in enumerate(self.data.get("vehicles", [])):
            if vehicle["id"] == vehicle_id:
                self.data["vehicles"][i] = updated_vehicle
                self.save()
                return True
        return False
    
    def delete_vehicle(self, vehicle_id: str):
        """Delete a vehicle"""
        if "vehicles" in self.data:
            self.data["vehicles"] = [v for v in self.data["vehicles"] if v["id"] != vehicle_id]
            self.save()
    
    # Access Log operations
    def add_access_log(self, log_dict: Dict[str, Any]):
        """Add a new access log"""
        if "access_logs" not in self.data:
            self.data["access_logs"] = []
        self.data["access_logs"].append(log_dict)
        self.save()
    
    def get_all_access_logs(self) -> List[Dict[str, Any]]:
        """Get all access logs"""
        return self.data.get("access_logs", [])
    
    def get_access_log_by_id(self, log_id: str) -> Optional[Dict[str, Any]]:
        """Get an access log by ID"""
        for log in self.data.get("access_logs", []):
            if log["id"] == log_id:
                return log
        return None
    
    def get_access_logs_by_vehicle(self, vehicle_id: str) -> List[Dict[str, Any]]:
        """Get all access logs for a vehicle"""
        return [log for log in self.data.get("access_logs", []) if log["vehicle_id"] == vehicle_id]
    
    def update_access_log(self, log_id: str, updated_log: Dict[str, Any]):
        """Update an access log"""
        for i, log in enumerate(self.data.get("access_logs", [])):
            if log["id"] == log_id:
                self.data["access_logs"][i] = updated_log
                self.save()
                return True
        return False
    
    # Guest Pass operations
    def add_guest_pass(self, pass_dict: Dict[str, Any]):
        """Add a new guest pass"""
        if "guest_passes" not in self.data:
            self.data["guest_passes"] = []
        self.data["guest_passes"].append(pass_dict)
        self.save()
    
    def get_all_guest_passes(self) -> List[Dict[str, Any]]:
        """Get all guest passes"""
        return self.data.get("guest_passes", [])
    
    def get_guest_pass_by_id(self, pass_id: str) -> Optional[Dict[str, Any]]:
        """Get a guest pass by ID"""
        for gpass in self.data.get("guest_passes", []):
            if gpass["id"] == pass_id:
                return gpass
        return None
    
    def update_guest_pass(self, pass_id: str, updated_pass: Dict[str, Any]):
        """Update a guest pass"""
        for i, gpass in enumerate(self.data.get("guest_passes", [])):
            if gpass["id"] == pass_id:
                self.data["guest_passes"][i] = updated_pass
                self.save()
                return True
        return False
    
    def delete_guest_pass(self, pass_id: str):
        """Delete a guest pass"""
        if "guest_passes" in self.data:
            self.data["guest_passes"] = [gp for gp in self.data["guest_passes"] if gp["id"] != pass_id]
            self.save()
    
    # Waitlist operations
    def add_waitlist_entry(self, entry_dict: Dict[str, Any]):
        """Add a new waitlist entry"""
        if "waitlist" not in self.data:
            self.data["waitlist"] = []
        self.data["waitlist"].append(entry_dict)
        self.save()
    
    def get_all_waitlist_entries(self) -> List[Dict[str, Any]]:
        """Get all waitlist entries"""
        return self.data.get("waitlist", [])
    
    def get_waitlist_entry_by_id(self, entry_id: str) -> Optional[Dict[str, Any]]:
        """Get a waitlist entry by ID"""
        for entry in self.data.get("waitlist", []):
            if entry["id"] == entry_id:
                return entry
        return None
    
    def get_waitlist_by_garage(self, garage_id: str) -> List[Dict[str, Any]]:
        """Get all waitlist entries for a garage"""
        return [w for w in self.data.get("waitlist", []) if w["garage_id"] == garage_id]
    
    def update_waitlist_entry(self, entry_id: str, updated_entry: Dict[str, Any]):
        """Update a waitlist entry"""
        for i, entry in enumerate(self.data.get("waitlist", [])):
            if entry["id"] == entry_id:
                self.data["waitlist"][i] = updated_entry
                self.save()
                return True
        return False
    
    def delete_waitlist_entry(self, entry_id: str):
        """Delete a waitlist entry"""
        if "waitlist" in self.data:
            self.data["waitlist"] = [w for w in self.data["waitlist"] if w["id"] != entry_id]
            self.save()
