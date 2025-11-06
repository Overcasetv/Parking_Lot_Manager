"""
Parking Lot Management System - Main Application
A CLI application for managing parking lot clients, garage spaces, and subscriptions.
"""
import os
from database import Database
from client_service import ClientService
from garage_service import GarageService
from subscription_service import SubscriptionService
from models import PaymentStatus


class ParkingLotApp:
    """Main application class"""
    
    def __init__(self):
        self.db = Database()
        self.client_service = ClientService(self.db)
        self.garage_service = GarageService(self.db)
        self.subscription_service = SubscriptionService(self.db)
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def display_main_menu(self):
        """Display the main menu"""
        print("\n" + "="*60)
        print(" " * 15 + "PARKING LOT MANAGEMENT SYSTEM")
        print("="*60)
        print("1. Client Management")
        print("2. Garage Management")
        print("3. Subscription Management")
        print("4. Exit")
        print("="*60)
    
    def display_client_menu(self):
        """Display client management menu"""
        print("\n" + "="*60)
        print(" " * 20 + "CLIENT MANAGEMENT")
        print("="*60)
        print("1. Add Client")
        print("2. List All Clients")
        print("3. Search Clients")
        print("4. Update Client")
        print("5. Delete Client")
        print("6. Back to Main Menu")
        print("="*60)
    
    def display_garage_menu(self):
        """Display garage management menu"""
        print("\n" + "="*60)
        print(" " * 20 + "GARAGE MANAGEMENT")
        print("="*60)
        print("1. Add Garage Space")
        print("2. List All Garage Spaces")
        print("3. Update Garage Space")
        print("4. Delete Garage Space")
        print("5. Back to Main Menu")
        print("="*60)
    
    def display_subscription_menu(self):
        """Display subscription management menu"""
        print("\n" + "="*60)
        print(" " * 18 + "SUBSCRIPTION MANAGEMENT")
        print("="*60)
        print("1. Create Subscription")
        print("2. List All Subscriptions")
        print("3. Update Payment Status")
        print("4. List by Payment Status")
        print("5. Delete Subscription")
        print("6. Back to Main Menu")
        print("="*60)
    
    # Client Management Methods
    def add_client(self):
        """Add a new client"""
        print("\n--- Add New Client ---")
        name = input("Enter client name: ").strip()
        email = input("Enter client email: ").strip()
        phone = input("Enter client phone: ").strip()
        
        if not name or not email or not phone:
            print("Error: All fields are required!")
            return
        
        client = self.client_service.add_client(name, email, phone)
        print(f"\n✓ Client added successfully!")
        print(f"  ID: {client.id}")
        print(f"  Name: {client.name}")
    
    def update_client(self):
        """Update an existing client"""
        print("\n--- Update Client ---")
        self.client_service.list_clients()
        client_id = input("Enter client ID to update: ").strip()
        
        client = self.client_service.get_client_by_id(client_id)
        if not client:
            print("Error: Client not found!")
            return
        
        print(f"\nCurrent details: {client.name} | {client.email} | {client.phone}")
        print("Leave blank to keep current value")
        
        name = input("New name: ").strip()
        email = input("New email: ").strip()
        phone = input("New phone: ").strip()
        
        if self.client_service.update_client(client_id, name or None, email or None, phone or None):
            print("\n✓ Client updated successfully!")
        else:
            print("\n✗ Failed to update client")
    
    def delete_client(self):
        """Delete a client"""
        print("\n--- Delete Client ---")
        self.client_service.list_clients()
        client_id = input("Enter client ID to delete: ").strip()
        
        confirm = input("Are you sure? (yes/no): ").strip().lower()
        if confirm == 'yes':
            if self.client_service.delete_client(client_id):
                print("\n✓ Client deleted successfully!")
            else:
                print("\n✗ Failed to delete client (may have active subscriptions)")
    
    def search_clients(self):
        """Search for clients"""
        print("\n--- Search Clients ---")
        search_term = input("Enter search term (name, email, phone, or ID): ").strip()
        
        if not search_term:
            print("Error: Search term cannot be empty!")
            return
        
        results = self.client_service.search_clients(search_term)
        
        if not results:
            print(f"\nNo clients found matching '{search_term}'")
            return
        
        print(f"\nFound {len(results)} client(s):")
        print("\n" + "="*80)
        print(f"{'ID':<15} {'Name':<20} {'Email':<25} {'Phone':<15}")
        print("="*80)
        for client in results:
            print(f"{client.id:<15} {client.name:<20} {client.email:<25} {client.phone:<15}")
        print("="*80 + "\n")
    
    # Garage Management Methods
    def add_garage(self):
        """Add a new garage space"""
        print("\n--- Add New Garage Space ---")
        space_number = input("Enter space number: ").strip()
        location = input("Enter location: ").strip()
        size = input("Enter size (small/medium/large): ").strip().lower()
        
        if not space_number or not location or not size:
            print("Error: All fields are required!")
            return
        
        if size not in ['small', 'medium', 'large']:
            print("Error: Size must be small, medium, or large")
            return
        
        garage = self.garage_service.add_garage(space_number, location, size)
        print(f"\n✓ Garage space added successfully!")
        print(f"  ID: {garage.id}")
        print(f"  Space #: {garage.space_number}")
    
    def update_garage(self):
        """Update an existing garage space"""
        print("\n--- Update Garage Space ---")
        self.garage_service.list_garages()
        garage_id = input("Enter garage ID to update: ").strip()
        
        garage = self.garage_service.get_garage_by_id(garage_id)
        if not garage:
            print("Error: Garage not found!")
            return
        
        print(f"\nCurrent details: Space #{garage.space_number} | {garage.location} | {garage.size}")
        print("Leave blank to keep current value")
        
        space_number = input("New space number: ").strip()
        location = input("New location: ").strip()
        size = input("New size (small/medium/large): ").strip().lower()
        
        if size and size not in ['small', 'medium', 'large', '']:
            print("Error: Size must be small, medium, or large")
            return
        
        if self.garage_service.update_garage(
            garage_id, 
            space_number or None, 
            location or None, 
            size or None
        ):
            print("\n✓ Garage space updated successfully!")
        else:
            print("\n✗ Failed to update garage space")
    
    def delete_garage(self):
        """Delete a garage space"""
        print("\n--- Delete Garage Space ---")
        self.garage_service.list_garages()
        garage_id = input("Enter garage ID to delete: ").strip()
        
        confirm = input("Are you sure? (yes/no): ").strip().lower()
        if confirm == 'yes':
            if self.garage_service.delete_garage(garage_id):
                print("\n✓ Garage space deleted successfully!")
            else:
                print("\n✗ Failed to delete garage (may have active subscriptions)")
    
    # Subscription Management Methods
    def create_subscription(self):
        """Create a new subscription"""
        print("\n--- Create New Subscription ---")
        
        print("\nAvailable Clients:")
        self.client_service.list_clients()
        client_id = input("Enter client ID: ").strip()
        
        print("\nAvailable Garage Spaces:")
        self.garage_service.list_garages()
        garage_id = input("Enter garage ID: ").strip()
        
        start_date = input("Enter start date (YYYY-MM-DD): ").strip()
        end_date = input("Enter end date (YYYY-MM-DD): ").strip()
        amount = input("Enter subscription amount: ").strip()
        
        print(f"\nPayment Status Options: {PaymentStatus.PAID.value}, {PaymentStatus.PENDING.value}, {PaymentStatus.NOT_PAID.value}")
        payment_status = input("Enter payment status (default: pending): ").strip() or PaymentStatus.PENDING.value
        
        try:
            amount_float = float(amount)
        except ValueError:
            print("Error: Invalid amount!")
            return
        
        subscription = self.subscription_service.create_subscription(
            client_id, garage_id, start_date, end_date, amount_float, payment_status
        )
        
        if subscription:
            print(f"\n✓ Subscription created successfully!")
            print(f"  ID: {subscription.id}")
    
    def update_payment_status(self):
        """Update subscription payment status"""
        print("\n--- Update Payment Status ---")
        self.subscription_service.list_subscriptions()
        subscription_id = input("Enter subscription ID: ").strip()
        
        print(f"\nPayment Status Options:")
        print(f"  1. {PaymentStatus.PAID.value}")
        print(f"  2. {PaymentStatus.PENDING.value}")
        print(f"  3. {PaymentStatus.NOT_PAID.value}")
        
        choice = input("Select payment status (1-3): ").strip()
        
        status_map = {
            '1': PaymentStatus.PAID.value,
            '2': PaymentStatus.PENDING.value,
            '3': PaymentStatus.NOT_PAID.value
        }
        
        payment_status = status_map.get(choice)
        if not payment_status:
            print("Error: Invalid choice!")
            return
        
        if self.subscription_service.update_payment_status(subscription_id, payment_status):
            print(f"\n✓ Payment status updated to '{payment_status}'!")
        else:
            print("\n✗ Failed to update payment status")
    
    def list_subscriptions_by_status(self):
        """List subscriptions filtered by payment status"""
        print("\n--- List Subscriptions by Status ---")
        print(f"1. {PaymentStatus.PAID.value}")
        print(f"2. {PaymentStatus.PENDING.value}")
        print(f"3. {PaymentStatus.NOT_PAID.value}")
        
        choice = input("Select status (1-3): ").strip()
        
        status_map = {
            '1': PaymentStatus.PAID.value,
            '2': PaymentStatus.PENDING.value,
            '3': PaymentStatus.NOT_PAID.value
        }
        
        payment_status = status_map.get(choice)
        if payment_status:
            self.subscription_service.list_subscriptions_by_status(payment_status)
        else:
            print("Error: Invalid choice!")
    
    def delete_subscription(self):
        """Delete a subscription"""
        print("\n--- Delete Subscription ---")
        self.subscription_service.list_subscriptions()
        subscription_id = input("Enter subscription ID to delete: ").strip()
        
        confirm = input("Are you sure? (yes/no): ").strip().lower()
        if confirm == 'yes':
            if self.subscription_service.delete_subscription(subscription_id):
                print("\n✓ Subscription deleted successfully!")
            else:
                print("\n✗ Failed to delete subscription")
    
    # Menu Handlers
    def handle_client_menu(self):
        """Handle client management menu"""
        while True:
            self.display_client_menu()
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                self.add_client()
            elif choice == '2':
                self.client_service.list_clients()
            elif choice == '3':
                self.search_clients()
            elif choice == '4':
                self.update_client()
            elif choice == '5':
                self.delete_client()
            elif choice == '6':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def handle_garage_menu(self):
        """Handle garage management menu"""
        while True:
            self.display_garage_menu()
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                self.add_garage()
            elif choice == '2':
                self.garage_service.list_garages()
            elif choice == '3':
                self.update_garage()
            elif choice == '4':
                self.delete_garage()
            elif choice == '5':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def handle_subscription_menu(self):
        """Handle subscription management menu"""
        while True:
            self.display_subscription_menu()
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                self.create_subscription()
            elif choice == '2':
                self.subscription_service.list_subscriptions()
            elif choice == '3':
                self.update_payment_status()
            elif choice == '4':
                self.list_subscriptions_by_status()
            elif choice == '5':
                self.delete_subscription()
            elif choice == '6':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def run(self):
        """Run the main application loop"""
        print("\nWelcome to Parking Lot Management System!")
        
        while True:
            self.display_main_menu()
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                self.handle_client_menu()
            elif choice == '2':
                self.handle_garage_menu()
            elif choice == '3':
                self.handle_subscription_menu()
            elif choice == '4':
                print("\nThank you for using Parking Lot Management System!")
                print("Goodbye!\n")
                break
            else:
                print("Invalid choice! Please try again.")


def main():
    """Main entry point"""
    app = ParkingLotApp()
    app.run()


if __name__ == "__main__":
    main()
