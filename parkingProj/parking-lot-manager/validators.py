"""
Input validation utilities for the Parking Lot Management System
"""
import re
from datetime import datetime
from typing import Tuple


class Validator:
    """Input validation helper class"""
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, str]:
        """Validate email format"""
        if not email:
            return False, "Email is required"
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, email):
            return True, ""
        return False, "Invalid email format (e.g., user@example.com)"
    
    @staticmethod
    def validate_phone(phone: str) -> Tuple[bool, str]:
        """Validate and format phone number"""
        if not phone:
            return False, "Phone number is required"
        
        # Extract digits only
        digits = re.sub(r'\D', '', phone)
        
        if len(digits) < 10:
            return False, "Phone number must have at least 10 digits"
        
        return True, ""
    
    @staticmethod
    def format_phone(phone: str) -> str:
        """Format phone number to standard format"""
        digits = re.sub(r'\D', '', phone)
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        elif len(digits) == 11 and digits[0] == '1':
            return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
        return phone
    
    @staticmethod
    def validate_name(name: str) -> Tuple[bool, str]:
        """Validate name"""
        if not name:
            return False, "Name is required"
        
        if len(name) < 2:
            return False, "Name must be at least 2 characters"
        
        if len(name) > 100:
            return False, "Name must be less than 100 characters"
        
        return True, ""
    
    @staticmethod
    def validate_date(date_str: str) -> Tuple[bool, str]:
        """Validate date format (YYYY-MM-DD)"""
        if not date_str:
            return False, "Date is required"
        
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return True, ""
        except ValueError:
            return False, "Invalid date format. Use YYYY-MM-DD"
    
    @staticmethod
    def validate_date_range(start_date: str, end_date: str) -> Tuple[bool, str]:
        """Validate date range"""
        valid_start, msg_start = Validator.validate_date(start_date)
        if not valid_start:
            return False, f"Start date: {msg_start}"
        
        valid_end, msg_end = Validator.validate_date(end_date)
        if not valid_end:
            return False, f"End date: {msg_end}"
        
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        if end <= start:
            return False, "End date must be after start date"
        
        return True, ""
    
    @staticmethod
    def validate_amount(amount_str: str) -> Tuple[bool, str, float]:
        """Validate amount"""
        if not amount_str:
            return False, "Amount is required", 0.0
        
        try:
            amount = float(amount_str)
            if amount <= 0:
                return False, "Amount must be greater than 0", 0.0
            if amount > 1000000:
                return False, "Amount exceeds maximum limit", 0.0
            return True, "", amount
        except ValueError:
            return False, "Invalid amount format", 0.0
    
    @staticmethod
    def validate_space_number(space_number: str) -> Tuple[bool, str]:
        """Validate space number"""
        if not space_number:
            return False, "Space number is required"
        
        if len(space_number) > 20:
            return False, "Space number too long (max 20 characters)"
        
        return True, ""
    
    @staticmethod
    def validate_location(location: str) -> Tuple[bool, str]:
        """Validate location"""
        if not location:
            return False, "Location is required"
        
        if len(location) < 2:
            return False, "Location must be at least 2 characters"
        
        return True, ""
