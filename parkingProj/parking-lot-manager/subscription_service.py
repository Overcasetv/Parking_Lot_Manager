"""
Service layer for managing subscriptions
"""
import uuid
from datetime import datetime
from typing import List, Optional
from models import Subscription, PaymentStatus
from database import Database


class SubscriptionService:
    """Subscription management service"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def create_subscription(self, client_id: str, garage_id: str, start_date: str, 
                           end_date: str, amount: float, spot_number: int = None,
                           payment_status: str = PaymentStatus.PENDING.value) -> Optional[Subscription]:
        """Create a new subscription"""
        # Verify client exists
        client = self.db.get_client_by_id(client_id)
        if not client:
            print(f"Error: Client with ID {client_id} not found")
            return None
        
        # Verify garage exists
        garage = self.db.get_garage_by_id(garage_id)
        if not garage:
            print(f"Error: Garage with ID {garage_id} not found")
            return None
        
        # Parse garage size to get total spots
        try:
            total_spots = int(garage.get('size', '1'))
        except ValueError:
            total_spots = 1
        
        # Get occupied spots
        occupied_spots = garage.get('occupied_spots', [])
        
        # If spot_number not provided, auto-assign first available
        if spot_number is None:
            available_spots = [i for i in range(1, total_spots + 1) if i not in occupied_spots]
            if not available_spots:
                print(f"Error: All spots in garage {garage.get('name', garage.get('space_number'))} are occupied")
                return None
            spot_number = available_spots[0]
        else:
            # Validate spot_number
            if spot_number < 1 or spot_number > total_spots:
                print(f"Error: Spot number must be between 1 and {total_spots}")
                return None
            if spot_number in occupied_spots:
                print(f"Error: Spot {spot_number} is already occupied")
                return None
        
        subscription = Subscription(
            id=str(uuid.uuid4()),
            client_id=client_id,
            garage_id=garage_id,
            start_date=start_date,
            end_date=end_date,
            payment_status=payment_status,
            amount=amount,
            created_at=datetime.now().isoformat(),
            spot_number=spot_number
        )
        
        self.db.add_subscription(subscription.to_dict())
        
        # Update garage occupied spots and mark as occupied if all spots taken
        if 'occupied_spots' not in garage:
            garage['occupied_spots'] = []
        garage['occupied_spots'].append(spot_number)
        garage['is_occupied'] = len(garage['occupied_spots']) >= total_spots
        garage["client_id"] = client_id
        garage["client_name"] = client.get("name", "Unknown")
        self.db.update_garage(garage_id, garage)
        
        return subscription
    
    def get_all_subscriptions(self) -> List[Subscription]:
        """Get all subscriptions"""
        return [Subscription.from_dict(s) for s in self.db.get_all_subscriptions()]
    
    def get_subscription_by_id(self, subscription_id: str) -> Optional[Subscription]:
        """Get a subscription by ID"""
        subscription_dict = self.db.get_subscription_by_id(subscription_id)
        return Subscription.from_dict(subscription_dict) if subscription_dict else None
    
    def update_payment_status(self, subscription_id: str, payment_status: str) -> bool:
        """Update the payment status of a subscription"""
        # Validate payment status
        valid_statuses = [status.value for status in PaymentStatus]
        if payment_status not in valid_statuses:
            print(f"Error: Invalid payment status. Must be one of: {', '.join(valid_statuses)}")
            return False
        
        subscription_dict = self.db.get_subscription_by_id(subscription_id)
        if not subscription_dict:
            print(f"Error: Subscription with ID {subscription_id} not found")
            return False
        
        subscription_dict["payment_status"] = payment_status
        return self.db.update_subscription(subscription_id, subscription_dict)
    
    def delete_subscription(self, subscription_id: str) -> bool:
        """Delete a subscription"""
        subscription_dict = self.db.get_subscription_by_id(subscription_id)
        if not subscription_dict:
            return False
        
        # Mark garage as available and remove spot from occupied list
        garage_id = subscription_dict.get("garage_id")
        spot_number = subscription_dict.get("spot_number")
        
        if garage_id:
            garage = self.db.get_garage_by_id(garage_id)
            if garage:
                # Remove spot from occupied_spots
                occupied_spots = garage.get('occupied_spots', [])
                if spot_number and spot_number in occupied_spots:
                    occupied_spots.remove(spot_number)
                    garage['occupied_spots'] = occupied_spots
                
                # Mark as available if no spots occupied
                garage["is_occupied"] = len(occupied_spots) > 0
                
                # Clear client info if no spots occupied
                if len(occupied_spots) == 0:
                    garage["client_id"] = None
                    garage["client_name"] = None
                
                self.db.update_garage(garage_id, garage)
        
        self.db.delete_subscription(subscription_id)
        return True
    
    def list_subscriptions(self):
        """List all subscriptions in a formatted way"""
        subscriptions = self.get_all_subscriptions()
        if not subscriptions:
            print("No subscriptions found.")
            return
        
        print("\n" + "="*140)
        print(f"{'ID':<38} {'Client ID':<38} {'Garage ID':<38} {'Status':<12} {'Amount':<10}")
        print("="*140)
        for sub in subscriptions:
            print(f"{sub.id:<38} {sub.client_id:<38} {sub.garage_id:<38} {sub.payment_status:<12} ${sub.amount:<10.2f}")
        print("="*140 + "\n")
    
    def get_subscriptions_by_client(self, client_id: str) -> List[Subscription]:
        """Get all subscriptions for a specific client"""
        return [Subscription.from_dict(s) for s in self.db.get_subscriptions_by_client(client_id)]
    
    def get_subscriptions_by_payment_status(self, payment_status: str) -> List[Subscription]:
        """Get all subscriptions by payment status"""
        all_subs = self.get_all_subscriptions()
        return [s for s in all_subs if s.payment_status == payment_status]
    
    def get_subscriptions_by_status(self, payment_status: str) -> List[Subscription]:
        """Alias for get_subscriptions_by_payment_status"""
        return self.get_subscriptions_by_payment_status(payment_status)
    
    def list_subscriptions_by_status(self, payment_status: str):
        """List subscriptions filtered by payment status"""
        subscriptions = self.get_subscriptions_by_payment_status(payment_status)
        if not subscriptions:
            print(f"No subscriptions with status '{payment_status}' found.")
            return
        
        print(f"\n{'='*140}")
        print(f"Subscriptions with status: {payment_status.upper()}")
        print(f"{'='*140}")
        print(f"{'ID':<38} {'Client ID':<38} {'Garage ID':<38} {'Amount':<10}")
        print("="*140)
        for sub in subscriptions:
            print(f"{sub.id:<38} {sub.client_id:<38} {sub.garage_id:<38} ${sub.amount:<10.2f}")
        print("="*140 + "\n")
