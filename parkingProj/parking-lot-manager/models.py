"""
Data models for the Parking Lot Management System
"""
from dataclasses import dataclass, asdict
from typing import Optional
from datetime import datetime
from enum import Enum


class PaymentStatus(Enum):
    """Subscription payment status"""
    PAID = "paid"
    PENDING = "pending"
    NOT_PAID = "not_paid"


@dataclass
class Client:
    """Client model"""
    id: str
    name: str
    email: str
    phone: str
    created_at: str
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        return Client(**data)


@dataclass
class Garage:
    """Garage/Parking space model"""
    id: str
    space_number: str
    location: str
    size: str  # small, medium, large
    is_occupied: bool
    name: str = "Unnamed Garage"  # Garage name (e.g., "North Parking", "Building A")
    client_id: Optional[str] = None
    client_name: Optional[str] = None  # For easy display
    occupied_spots: list = None  # List of occupied spot numbers [1, 3, 5]
    
    def __post_init__(self):
        """Initialize occupied_spots as empty list if None"""
        if self.occupied_spots is None:
            self.occupied_spots = []
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        # Handle old data without name field
        if 'name' not in data:
            data['name'] = "Unnamed Garage"
        if 'client_name' not in data:
            data['client_name'] = None
        if 'occupied_spots' not in data:
            data['occupied_spots'] = []
        return Garage(**data)


@dataclass
class Subscription:
    """Subscription model linking client to garage"""
    id: str
    client_id: str
    garage_id: str
    start_date: str
    end_date: str
    payment_status: str  # paid, pending, not_paid
    amount: float
    created_at: str
    spot_number: int = None  # Which specific spot (1-5) in the garage
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        # Handle old data without spot_number field
        if 'spot_number' not in data:
            data['spot_number'] = None
        return Subscription(**data)


@dataclass
class Vehicle:
    """Vehicle model for client vehicles"""
    id: str
    client_id: str
    plate_number: str
    make: str
    model: str
    color: str
    is_blacklisted: bool
    blacklist_reason: Optional[str]
    created_at: str
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        return Vehicle(**data)


@dataclass
class AccessLog:
    """Vehicle access log for entry/exit tracking"""
    id: str
    vehicle_id: str
    garage_id: str
    entry_time: str
    exit_time: Optional[str]
    duration_minutes: Optional[int]
    created_at: str
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        return AccessLog(**data)


@dataclass
class GuestPass:
    """Temporary guest pass model"""
    id: str
    guest_name: str
    guest_phone: str
    vehicle_plate: str
    vehicle_make: str
    vehicle_model: str
    valid_from: str
    valid_to: str
    garage_id: str
    issued_by: str  # Client ID who issued it
    status: str  # active, expired, revoked
    created_at: str
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        return GuestPass(**data)


@dataclass
class WaitlistEntry:
    """Waitlist entry for parking spaces"""
    id: str
    client_id: str
    garage_id: str
    requested_date: str
    priority: str  # high, medium, low
    status: str  # waiting, notified, assigned, cancelled
    notes: Optional[str]
    created_at: str
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data):
        return WaitlistEntry(**data)
