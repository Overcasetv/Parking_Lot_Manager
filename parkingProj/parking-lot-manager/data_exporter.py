"""
Data export utilities for reports and backups
"""
import csv
from datetime import datetime
from typing import List, Optional
from models import Client, Garage, Subscription


class DataExporter:
    """Export data to various formats"""
    
    def __init__(self, subscription_service=None):
        """Initialize with optional subscription service for payment info"""
        self.subscription_service = subscription_service
    
    def export_clients_to_csv(self, clients: List[Client], filename: str = None) -> str:
        """Export clients to CSV file with payment information"""
        if filename is None:
            filename = f"clients_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['ID', 'Name', 'Email', 'Phone', 'Address', 'Created At',
                         'Active Subscriptions', 'Total Paid', 'Total Pending', 'Total Amount']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for client in clients:
                # Get payment information if subscription service is available
                active_subs = 0
                total_paid = 0.0
                total_pending = 0.0
                total_amount = 0.0
                
                if self.subscription_service:
                    try:
                        subs = self.subscription_service.get_subscriptions_by_client(client.id)
                        active_subs = len(subs)
                        for sub in subs:
                            total_amount += sub.amount
                            if sub.payment_status == 'paid':
                                total_paid += sub.amount
                            elif sub.payment_status == 'pending':
                                total_pending += sub.amount
                    except:
                        pass
                
                writer.writerow({
                    'ID': client.id,
                    'Name': client.name,
                    'Email': client.email,
                    'Phone': client.phone,
                    'Address': client.address if hasattr(client, 'address') else 'N/A',
                    'Created At': client.created_at,
                    'Active Subscriptions': active_subs,
                    'Total Paid': f"${total_paid:.2f}",
                    'Total Pending': f"${total_pending:.2f}",
                    'Total Amount': f"${total_amount:.2f}"
                })
        
        return filename
    
    @staticmethod
    def export_garages_to_csv(garages: List[Garage], filename: str = None) -> str:
        """Export garages to CSV file"""
        if filename is None:
            filename = f"garages_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['ID', 'Space Number', 'Location', 'Size', 'Status', 'Client ID']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for garage in garages:
                writer.writerow({
                    'ID': garage.id,
                    'Space Number': garage.space_number,
                    'Location': garage.location,
                    'Size': garage.size,
                    'Status': 'Occupied' if garage.is_occupied else 'Available',
                    'Client ID': garage.client_id or 'N/A'
                })
        
        return filename
    
    @staticmethod
    def export_subscriptions_to_csv(subscriptions: List[Subscription], 
                                    clients: List[Client], 
                                    garages: List[Garage], 
                                    filename: str = None) -> str:
        """Export subscriptions to CSV file"""
        if filename is None:
            filename = f"subscriptions_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        # Create lookup dictionaries
        client_dict = {c.id: c.name for c in clients}
        garage_dict = {g.id: g.space_number for g in garages}
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['ID', 'Client Name', 'Garage Space', 'Start Date', 'End Date', 
                         'Amount', 'Payment Status', 'Created At']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for sub in subscriptions:
                writer.writerow({
                    'ID': sub.id,
                    'Client Name': client_dict.get(sub.client_id, 'Unknown'),
                    'Garage Space': garage_dict.get(sub.garage_id, 'Unknown'),
                    'Start Date': sub.start_date,
                    'End Date': sub.end_date,
                    'Amount': f"${sub.amount:.2f}",
                    'Payment Status': sub.payment_status,
                    'Created At': sub.created_at
                })
        
        return filename
    
    @staticmethod
    def generate_revenue_report(subscriptions: List[Subscription], filename: str = None) -> str:
        """Generate revenue report"""
        if filename is None:
            filename = f"revenue_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        from collections import defaultdict
        
        # Calculate revenue by status
        revenue_by_status = defaultdict(float)
        count_by_status = defaultdict(int)
        
        for sub in subscriptions:
            revenue_by_status[sub.payment_status] += sub.amount
            count_by_status[sub.payment_status] += 1
        
        total_revenue = sum(revenue_by_status.values())
        total_count = len(subscriptions)
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            writer.writerow(['Revenue Report'])
            writer.writerow(['Generated:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
            writer.writerow([])
            
            writer.writerow(['Payment Status', 'Count', 'Revenue', 'Percentage'])
            writer.writerow(['='*50])
            
            for status in ['paid', 'pending', 'not_paid']:
                count = count_by_status[status]
                revenue = revenue_by_status[status]
                percentage = (count / total_count * 100) if total_count > 0 else 0
                writer.writerow([
                    status.title(),
                    count,
                    f"${revenue:.2f}",
                    f"{percentage:.1f}%"
                ])
            
            writer.writerow(['='*50])
            writer.writerow(['TOTAL', total_count, f"${total_revenue:.2f}", '100%'])
        
        return filename
