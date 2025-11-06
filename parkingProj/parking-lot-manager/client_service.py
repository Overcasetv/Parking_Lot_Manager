"""
Service layer for managing clients
"""
import uuid
from datetime import datetime
from typing import List, Optional
from models import Client
from database import Database


class ClientService:
    """Client management service"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def generate_client_id(self, name: str, phone: str) -> str:
        """Generate client ID from first 4 letters of name and last 5 digits of phone"""
        # Extract first 4 letters from name (only alphabetic characters)
        name_letters = ''.join(c for c in name if c.isalpha())[:4].upper()
        # Pad with 'X' if less than 4 letters
        name_letters = name_letters.ljust(4, 'X')
        
        # Extract last 5 digits from phone
        phone_digits = ''.join(c for c in phone if c.isdigit())[-5:]
        # Pad with '0' if less than 5 digits
        phone_digits = phone_digits.rjust(5, '0')
        
        return f"{name_letters}{phone_digits}"
    
    def add_client(self, name: str, email: str, phone: str) -> Client:
        """Add a new client"""
        client_id = self.generate_client_id(name, phone)
        
        # Check if ID already exists, if so append a number
        base_id = client_id
        counter = 1
        while self.db.get_client_by_id(client_id):
            client_id = f"{base_id}{counter}"
            counter += 1
        
        client = Client(
            id=client_id,
            name=name,
            email=email,
            phone=phone,
            created_at=datetime.now().isoformat()
        )
        self.db.add_client(client.to_dict())
        return client
    
    def get_all_clients(self) -> List[Client]:
        """Get all clients"""
        return [Client.from_dict(c) for c in self.db.get_all_clients()]
    
    def get_client_by_id(self, client_id: str) -> Optional[Client]:
        """Get a client by ID"""
        client_dict = self.db.get_client_by_id(client_id)
        return Client.from_dict(client_dict) if client_dict else None
    
    def update_client(self, client_id: str, name: str = None, email: str = None, phone: str = None) -> bool:
        """Update a client"""
        client_dict = self.db.get_client_by_id(client_id)
        if not client_dict:
            return False
        
        if name:
            client_dict["name"] = name
        if email:
            client_dict["email"] = email
        if phone:
            client_dict["phone"] = phone
        
        return self.db.update_client(client_id, client_dict)
    
    def delete_client(self, client_id: str) -> bool:
        """Delete a client"""
        client = self.db.get_client_by_id(client_id)
        if not client:
            return False
        
        # Check if client has active subscriptions
        subscriptions = self.db.get_subscriptions_by_client(client_id)
        if subscriptions:
            print(f"Warning: Client has {len(subscriptions)} active subscription(s)")
            return False
        
        self.db.delete_client(client_id)
        return True
    
    def search_clients(self, search_term: str) -> List[Client]:
        """Search clients by name, email, phone, or ID"""
        all_clients = self.get_all_clients()
        search_term_lower = search_term.lower()
        
        results = []
        for client in all_clients:
            if (search_term_lower in client.name.lower() or
                search_term_lower in client.email.lower() or
                search_term_lower in client.phone.lower() or
                search_term_lower in client.id.lower()):
                results.append(client)
        
        return results
    
    def list_clients(self):
        """List all clients in a formatted way"""
        clients = self.get_all_clients()
        if not clients:
            print("No clients found.")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<38} {'Name':<20} {'Email':<25} {'Phone':<15}")
        print("="*80)
        for client in clients:
            print(f"{client.id:<38} {client.name:<20} {client.email:<25} {client.phone:<15}")
        print("="*80 + "\n")
