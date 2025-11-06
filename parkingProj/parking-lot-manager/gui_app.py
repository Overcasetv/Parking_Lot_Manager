"""
Parking Lot Management System - Professional GUI Application
A modern, enterprise-grade graphical user interface with advanced features.
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, timedelta
from pathlib import Path
from database import Database
from client_service import ClientService
from garage_service import GarageService
from subscription_service import SubscriptionService
from models import PaymentStatus
from validators import Validator
from audit_logger import AuditLogger
from data_exporter import DataExporter


class ParkingLotGUI:
    """Main Professional GUI Application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Parking Lot Management System - Professional Edition")
        self.root.geometry("1400x800")
        self.root.minsize(1200, 700)
        
        # Initialize services
        self.db = Database()
        self.client_service = ClientService(self.db)
        self.garage_service = GarageService(self.db)
        self.subscription_service = SubscriptionService(self.db)
        self.validator = Validator()
        self.audit_logger = AuditLogger()
        self.exporter = DataExporter(self.subscription_service)
        
        # Status bar message
        self.status_message = tk.StringVar()
        self.status_message.set("Ready")
        
        # Configure style
        self.setup_styles()
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create main layout
        self.create_widgets()
        
        # Create status bar
        self.create_status_bar()
        
        # Bind keyboard shortcuts
        self.bind_shortcuts()
        
    def setup_styles(self):
        """Configure professional ttk styles with futuristic cyberpunk theme"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Futuristic Cyberpunk Color Scheme
        bg_dark = "#0A1B2A"          # Very dark marine
        bg_main = "#1A2A40"          # Main dark marine
        bg_darker = "#122130"        # Darker marine
        bg_card = "#22354A"          # Card background
        border_color = "#3E4A59"     # Subtle gray border
        cyan_neon = "#00FFFF"        # Cyan neon accent
        cyan_light = "#D0EFFF"       # Light cyan electric
        text_secondary = "#AABBE0"   # Gray-blue text
        text_main = "#E0E0E0"        # Light text
        green_neon = "#00FF00"       # Green neon
        red_soft = "#FF6961"         # Soft red
        
        # Configure root colors
        self.root.configure(bg=bg_dark)
        
        # Frame styles
        style.configure("TFrame", background=bg_main)
        style.configure("Card.TFrame", background=bg_darker, relief="flat")
        
        # Label styles
        style.configure("TLabel", 
                       background=bg_main, 
                       foreground=text_main, 
                       font=("Segoe UI", 10))
        
        style.configure("Title.TLabel", 
                       font=("Segoe UI", 22, "bold"), 
                       foreground=cyan_light,
                       background=bg_main)
        
        style.configure("Subtitle.TLabel", 
                       font=("Segoe UI", 14, "bold"), 
                       foreground=cyan_light,
                       background=bg_main)
        
        style.configure("Accent.TLabel",
                       foreground=cyan_neon,
                       background=bg_main,
                       font=("Segoe UI", 10, "bold"))
        
        style.configure("Success.TLabel",
                       foreground=green_neon,
                       background=bg_main,
                       font=("Segoe UI", 10, "bold"))
        
        style.configure("Warning.TLabel",
                       foreground=red_soft,
                       background=bg_main,
                       font=("Segoe UI", 10, "bold"))
        
        # Button styles
        style.configure("TButton", 
                       font=("Segoe UI", 10, "bold"),
                       padding=10,
                       relief="flat")
        
        style.map("TButton",
                 background=[('active', bg_card), ('!disabled', bg_darker)],
                 foreground=[('active', cyan_light), ('!disabled', text_secondary)])
        
        style.configure("Accent.TButton", 
                       font=("Segoe UI", 11, "bold"),
                       padding=12,
                       relief="flat")
        
        style.map("Accent.TButton",
                 background=[('active', cyan_light), ('!disabled', cyan_neon)],
                 foreground=[('active', bg_dark), ('!disabled', bg_dark)])
        
        # Entry styles
        style.configure("TEntry",
                       fieldbackground=bg_darker,
                       background=bg_darker,
                       foreground=cyan_light,
                       bordercolor=border_color,
                       lightcolor=cyan_neon,
                       darkcolor=border_color,
                       insertcolor=cyan_neon,
                       relief="flat",
                       padding=8)
        
        # Combobox styles
        style.configure("TCombobox",
                       fieldbackground=bg_darker,
                       background=bg_darker,
                       foreground=cyan_light,
                       bordercolor=border_color,
                       arrowcolor=cyan_neon,
                       relief="flat",
                       padding=8)
        
        style.map("TCombobox",
                 fieldbackground=[('readonly', bg_darker)],
                 selectbackground=[('readonly', cyan_neon)],
                 selectforeground=[('readonly', bg_dark)])
        
        # Treeview styles (Tables)
        style.configure("Treeview", 
                       font=("Segoe UI", 9),
                       rowheight=30,
                       background=bg_darker,
                       fieldbackground=bg_darker,
                       foreground=text_main,
                       bordercolor=border_color,
                       relief="flat")
        
        style.configure("Treeview.Heading", 
                       font=("Segoe UI", 10, "bold"),
                       background=bg_card,
                       foreground=cyan_light,
                       relief="flat",
                       borderwidth=1)
        
        style.map("Treeview.Heading",
                 background=[('active', cyan_neon)],
                 foreground=[('active', bg_dark)])
        
        style.map("Treeview",
                 background=[('selected', bg_card)],
                 foreground=[('selected', cyan_neon)])
        
        # Notebook (Tabs) styles
        style.configure("TNotebook", 
                       background=bg_main,
                       bordercolor=border_color,
                       relief="flat")
        
        style.configure("TNotebook.Tab",
                       background=bg_darker,
                       foreground=text_secondary,
                       padding=[20, 10],
                       font=("Segoe UI", 11, "bold"),
                       relief="flat")
        
        style.map("TNotebook.Tab",
                 background=[('selected', bg_main), ('active', bg_card)],
                 foreground=[('selected', cyan_light), ('active', cyan_light)],
                 expand=[('selected', [1, 1, 1, 0])])
        
        # Radiobutton styles
        style.configure("TRadiobutton",
                       background=bg_main,
                       foreground=text_secondary,
                       font=("Segoe UI", 10))
        
        style.map("TRadiobutton",
                 background=[('active', bg_main)],
                 foreground=[('selected', cyan_light), ('active', cyan_light)])
        
        # Scrollbar styles
        style.configure("Vertical.TScrollbar",
                       background=bg_darker,
                       troughcolor=bg_card,
                       bordercolor=border_color,
                       arrowcolor=cyan_neon,
                       relief="flat")
        
        style.configure("Horizontal.TScrollbar",
                       background=bg_darker,
                       troughcolor=bg_card,
                       bordercolor=border_color,
                       arrowcolor=cyan_neon,
                       relief="flat")
        
    def create_menu_bar(self):
        """Create professional menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Clients (CSV)", command=self.export_clients_csv, accelerator="Ctrl+E")
        file_menu.add_command(label="Export Garages (CSV)", command=self.export_garages_csv)
        file_menu.add_command(label="Export Subscriptions (CSV)", command=self.export_subscriptions_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Generate Revenue Report", command=self.generate_revenue_report, accelerator="Ctrl+R")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit, accelerator="Ctrl+Q")
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Refresh All", command=self.refresh_all_data, accelerator="F5")
        view_menu.add_command(label="Dashboard", command=lambda: self.notebook.select(3))
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="User Guide", command=self.show_user_guide, accelerator="F1")
        help_menu.add_command(label="About", command=self.show_about)
        
    def create_status_bar(self):
        """Create status bar at bottom"""
        status_frame = ttk.Frame(self.root, relief=tk.SUNKEN)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        ttk.Label(status_frame, textvariable=self.status_message, 
                 font=("Arial", 9)).pack(side=tk.LEFT, padx=10, pady=5)
        
        # Add timestamp
        self.time_label = ttk.Label(status_frame, text="", font=("Arial", 9))
        self.time_label.pack(side=tk.RIGHT, padx=10, pady=5)
        self.update_time()
        
    def update_time(self):
        """Update time in status bar"""
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)
        
    def set_status(self, message: str, duration: int = 3000):
        """Set status bar message"""
        self.status_message.set(message)
        if duration > 0:
            self.root.after(duration, lambda: self.status_message.set("Ready"))
        
    def bind_shortcuts(self):
        """Bind keyboard shortcuts"""
        self.root.bind("<F1>", lambda e: self.show_user_guide())
        self.root.bind("<F5>", lambda e: self.refresh_all_data())
        self.root.bind("<Control-e>", lambda e: self.export_clients_csv())
        self.root.bind("<Control-r>", lambda e: self.generate_revenue_report())
        self.root.bind("<Control-q>", lambda e: self.root.quit())
        
    def create_widgets(self):
        """Create main GUI widgets"""
        # Main title with style
        title_frame = ttk.Frame(self.root)
        title_frame.pack(fill=tk.X, padx=20, pady=15)
        
        title_label = ttk.Label(
            title_frame, 
            text="🅿️ Parking Lot Management System - Professional Edition", 
            style="Title.TLabel"
        )
        title_label.pack(side=tk.LEFT)
        
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_clients_tab()
        self.create_garages_tab()
        self.create_subscriptions_tab()
        
    def create_clients_tab(self):
        """Create the clients management tab"""
        clients_frame = ttk.Frame(self.notebook)
        self.notebook.add(clients_frame, text="👤 Clients")
        
        # Left panel - Form
        left_panel = ttk.Frame(clients_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        # Form title
        form_title = ttk.Label(left_panel, text="Client Information", style="Subtitle.TLabel")
        form_title.pack(pady=(0, 10))
        
        # Form fields
        ttk.Label(left_panel, text="Name:").pack(anchor=tk.W)
        self.client_name_entry = ttk.Entry(left_panel, width=30)
        self.client_name_entry.pack(pady=(0, 10), fill=tk.X)
        
        ttk.Label(left_panel, text="Email:").pack(anchor=tk.W)
        self.client_email_entry = ttk.Entry(left_panel, width=30)
        self.client_email_entry.pack(pady=(0, 10), fill=tk.X)
        
        ttk.Label(left_panel, text="Phone:").pack(anchor=tk.W)
        self.client_phone_entry = ttk.Entry(left_panel, width=30)
        self.client_phone_entry.pack(pady=(0, 5), fill=tk.X)
        self.client_phone_entry.bind("<FocusOut>", self.format_phone_number)
        
        # Preview ID
        self.client_id_preview = ttk.Label(left_panel, text="ID Preview: ----", 
                                           font=("Arial", 9, "italic"), foreground="#666")
        self.client_id_preview.pack(anchor=tk.W, pady=(0, 10))
        self.client_name_entry.bind("<KeyRelease>", self.update_client_id_preview)
        self.client_phone_entry.bind("<KeyRelease>", self.update_client_id_preview)
        
        # Buttons
        btn_frame = ttk.Frame(left_panel)
        btn_frame.pack(pady=10, fill=tk.X)
        
        ttk.Button(btn_frame, text="Add New Client", command=self.add_client_validated).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update Client", command=self.update_client_validated).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete Client", command=self.delete_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_client_form).pack(side=tk.LEFT, padx=5)
        
        # Document management buttons
        doc_frame = ttk.Frame(left_panel)
        doc_frame.pack(pady=5, fill=tk.X)
        
        ttk.Label(doc_frame, text="📁 Client Documents:", style="TLabel").pack(side=tk.LEFT, padx=5)
        ttk.Button(doc_frame, text="Upload Document", command=self.upload_client_document).pack(side=tk.LEFT, padx=5)
        ttk.Button(doc_frame, text="📁 View Documents", command=self.open_client_documents).pack(side=tk.LEFT, padx=5)
        
        # Export button
        export_frame = ttk.Frame(left_panel)
        export_frame.pack(pady=5, fill=tk.X)
        
        ttk.Label(export_frame, text="📊 Data Export:", style="TLabel").pack(side=tk.LEFT, padx=5)
        ttk.Button(export_frame, text="📥 Export to CSV", command=self.export_clients_csv).pack(side=tk.LEFT, padx=5)
        
        # Right panel - List
        right_panel = ttk.Frame(clients_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        list_title = ttk.Label(right_panel, text="All Clients", style="Subtitle.TLabel")
        list_title.pack(pady=(0, 10))
        
        # Search bar
        search_frame = ttk.Frame(right_panel)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(search_frame, text="🔍 Search Client").pack(side=tk.LEFT, padx=5)
        self.client_search_entry = ttk.Entry(search_frame, width=30)
        self.client_search_entry.pack(side=tk.LEFT, padx=5)
        self.client_search_entry.bind("<KeyRelease>", lambda e: self.search_clients())
        ttk.Button(search_frame, text="Clear", command=self.clear_client_search).pack(side=tk.LEFT, padx=5)
        
        # Treeview
        columns = ("ID", "Name", "Email", "Phone", "Payment Status", "Created")
        self.clients_tree = ttk.Treeview(right_panel, columns=columns, show="headings", height=20)
        
        widths = [100, 140, 180, 120, 110, 100]
        for col, width in zip(columns, widths):
            self.clients_tree.heading(col, text=col)
            self.clients_tree.column(col, width=width)
        
        self.clients_tree.pack(fill=tk.BOTH, expand=True)
        self.clients_tree.bind("<ButtonRelease-1>", self.on_client_select)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(right_panel, orient=tk.VERTICAL, command=self.clients_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.clients_tree.configure(yscrollcommand=scrollbar.set)
        
        # Refresh button
        ttk.Button(right_panel, text="🔄 Refresh", command=self.refresh_clients).pack(pady=5)
        
        # Load initial data
        self.refresh_clients()
        
    def create_garages_tab(self):
        """Create the garage management tab"""
        garages_frame = ttk.Frame(self.notebook)
        self.notebook.add(garages_frame, text="🏢 Garages")
        
        # Left panel - Form
        left_panel = ttk.Frame(garages_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        form_title = ttk.Label(left_panel, text="Garage Information", style="Subtitle.TLabel")
        form_title.pack(pady=(0, 10))
        
        # Form fields
        ttk.Label(left_panel, text="Garage Name:").pack(anchor=tk.W)
        self.garage_name_entry = ttk.Entry(left_panel, width=30)
        self.garage_name_entry.pack(pady=(0, 10), fill=tk.X)
        
        ttk.Label(left_panel, text="Space Number:").pack(anchor=tk.W)
        self.garage_space_entry = ttk.Entry(left_panel, width=30)
        self.garage_space_entry.pack(pady=(0, 10), fill=tk.X)
        
        ttk.Label(left_panel, text="Location:").pack(anchor=tk.W)
        self.garage_location_entry = ttk.Entry(left_panel, width=30)
        self.garage_location_entry.pack(pady=(0, 10), fill=tk.X)
        
        ttk.Label(left_panel, text="Size (spots):").pack(anchor=tk.W)
        self.garage_size_entry = ttk.Entry(left_panel, width=30)
        self.garage_size_entry.insert(0, "1")
        self.garage_size_entry.pack(pady=(0, 5), fill=tk.X)
        
        # Helper text
        helper_label = ttk.Label(left_panel, text="Enter the total number of parking spots (e.g., 5)", 
                                style="TLabel", foreground="#AABBE0")
        helper_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Buttons
        btn_frame = ttk.Frame(left_panel)
        btn_frame.pack(pady=10, fill=tk.X)
        
        ttk.Button(btn_frame, text="Add New Garage", command=self.add_garage_validated).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update Garage", command=self.update_garage_validated).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete Garage", command=self.delete_garage).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_garage_form).pack(side=tk.LEFT, padx=5)
        
        # Right panel - List
        right_panel = ttk.Frame(garages_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        list_title = ttk.Label(right_panel, text="All Garages", style="Subtitle.TLabel")
        list_title.pack(pady=(0, 10))
        
        # Treeview
        columns = ("ID", "Name", "Space #", "Location", "Size", "Status", "Assigned To")
        self.garages_tree = ttk.Treeview(right_panel, columns=columns, show="headings", height=20)
        
        widths = [100, 120, 80, 120, 80, 80, 150]
        for col, width in zip(columns, widths):
            self.garages_tree.heading(col, text=col)
            self.garages_tree.column(col, width=width)
        
        self.garages_tree.pack(fill=tk.BOTH, expand=True)
        self.garages_tree.bind("<ButtonRelease-1>", self.on_garage_select)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(right_panel, orient=tk.VERTICAL, command=self.garages_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.garages_tree.configure(yscrollcommand=scrollbar.set)
        
        # Refresh button
        ttk.Button(right_panel, text="🔄 Refresh", command=self.refresh_garages).pack(pady=5)
        
        # Load initial data
        self.refresh_garages()
        
    def create_subscriptions_tab(self):
        """Create the subscriptions management tab"""
        subscriptions_frame = ttk.Frame(self.notebook)
        self.notebook.add(subscriptions_frame, text="📋 Subscriptions")
        
        # Left panel - Form
        left_panel = ttk.Frame(subscriptions_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        form_title = ttk.Label(left_panel, text="Subscription Information", style="Subtitle.TLabel")
        form_title.pack(pady=(0, 10))
        
        # Client selection
        ttk.Label(left_panel, text="Client:").pack(anchor=tk.W)
        self.sub_client_var = tk.StringVar()
        self.sub_client_combo = ttk.Combobox(left_panel, textvariable=self.sub_client_var, state="readonly", width=28)
        self.sub_client_combo.pack(pady=(0, 10), fill=tk.X)
        
        # Garage selection
        ttk.Label(left_panel, text="Garage Space:").pack(anchor=tk.W)
        self.sub_garage_var = tk.StringVar()
        self.sub_garage_combo = ttk.Combobox(left_panel, textvariable=self.sub_garage_var, state="readonly", width=28)
        self.sub_garage_combo.pack(pady=(0, 10), fill=tk.X)
        self.sub_garage_combo.bind("<<ComboboxSelected>>", self.on_garage_selected)
        
        # Spot number selection (populated when garage is selected)
        ttk.Label(left_panel, text="Spot Number:").pack(anchor=tk.W)
        self.sub_spot_var = tk.StringVar()
        self.sub_spot_combo = ttk.Combobox(left_panel, textvariable=self.sub_spot_var, state="readonly", width=28)
        self.sub_spot_combo.pack(pady=(0, 10), fill=tk.X)
        
        # Start date
        ttk.Label(left_panel, text="Start Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.sub_start_date_entry = ttk.Entry(left_panel, width=30)
        self.sub_start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.sub_start_date_entry.pack(pady=(0, 5), fill=tk.X)
        
        # Quick date buttons
        quick_date_frame = ttk.Frame(left_panel)
        quick_date_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Button(quick_date_frame, text="Today", command=self.set_today_start, width=8).pack(side=tk.LEFT, padx=2)
        ttk.Button(quick_date_frame, text="+1 Month", command=self.set_end_one_month, width=10).pack(side=tk.LEFT, padx=2)
        ttk.Button(quick_date_frame, text="+3 Months", command=self.set_end_three_months, width=10).pack(side=tk.LEFT, padx=2)
        
        # End date
        ttk.Label(left_panel, text="End Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.sub_end_date_entry = ttk.Entry(left_panel, width=30)
        self.sub_end_date_entry.pack(pady=(0, 10), fill=tk.X)
        
        # Amount
        ttk.Label(left_panel, text="Amount ($):").pack(anchor=tk.W)
        self.sub_amount_entry = ttk.Entry(left_panel, width=30)
        self.sub_amount_entry.pack(pady=(0, 10), fill=tk.X)
        
        # Payment status
        ttk.Label(left_panel, text="Payment Status:").pack(anchor=tk.W)
        self.sub_payment_var = tk.StringVar(value=PaymentStatus.PENDING.value)
        payment_frame = ttk.Frame(left_panel)
        payment_frame.pack(pady=(0, 10), fill=tk.X)
        ttk.Radiobutton(payment_frame, text="Paid", variable=self.sub_payment_var, value=PaymentStatus.PAID.value).pack(anchor=tk.W)
        ttk.Radiobutton(payment_frame, text="Pending", variable=self.sub_payment_var, value=PaymentStatus.PENDING.value).pack(anchor=tk.W)
        ttk.Radiobutton(payment_frame, text="Not Paid", variable=self.sub_payment_var, value=PaymentStatus.NOT_PAID.value).pack(anchor=tk.W)
        
        # Buttons
        btn_frame = ttk.Frame(left_panel)
        btn_frame.pack(pady=10, fill=tk.X)
        
        ttk.Button(btn_frame, text="Create", command=self.create_subscription_validated).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update Status", command=self.update_subscription_status).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete", command=self.delete_subscription).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_subscription_form).pack(side=tk.LEFT, padx=5)
        
        # Right panel - List
        right_panel = ttk.Frame(subscriptions_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        list_title = ttk.Label(right_panel, text="All Subscriptions", style="Subtitle.TLabel")
        list_title.pack(pady=(0, 10))
        
        # Filter
        filter_frame = ttk.Frame(right_panel)
        filter_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(filter_frame, text="Filter by Status:").pack(side=tk.LEFT, padx=5)
        self.sub_filter_var = tk.StringVar(value="All")
        filter_combo = ttk.Combobox(filter_frame, textvariable=self.sub_filter_var, state="readonly", width=15)
        filter_combo['values'] = ("All", PaymentStatus.PAID.value, PaymentStatus.PENDING.value, PaymentStatus.NOT_PAID.value)
        filter_combo.pack(side=tk.LEFT, padx=5)
        filter_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh_subscriptions())
        
        # Action buttons frame - Place before treeview
        button_frame = ttk.Frame(right_panel)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(button_frame, text="🔄 Refresh", command=self.refresh_subscriptions).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="🧾 Generate Receipt", command=self.generate_receipt, 
                  style="Accent.TButton").pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="💳 Payment Reminder", command=self.generate_payment_reminder, 
                  style="Accent.TButton").pack(side=tk.LEFT, padx=5)
        
        # Treeview frame with scrollbar
        tree_frame = ttk.Frame(right_panel)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview
        columns = ("ID", "Client", "Garage", "Spot #", "Start", "End", "Amount", "Status")
        self.subscriptions_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=20)
        
        widths = [60, 120, 80, 60, 90, 90, 80, 90]
        for col, width in zip(columns, widths):
            self.subscriptions_tree.heading(col, text=col)
            self.subscriptions_tree.column(col, width=width)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.subscriptions_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.subscriptions_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.subscriptions_tree.configure(yscrollcommand=scrollbar.set)
        self.subscriptions_tree.bind("<ButtonRelease-1>", self.on_subscription_select)
        
        # Load initial data
        self.refresh_subscription_combos()
        self.refresh_subscriptions()
        
    def create_dashboard_tab(self):
        """Create the dashboard tab"""
        dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(dashboard_frame, text="📊 Dashboard")
        
        # Title
        title = ttk.Label(dashboard_frame, text="System Overview", style="Title.TLabel")
        title.pack(pady=20)
        
        # Stats frame
        stats_frame = ttk.Frame(dashboard_frame)
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)
        
        # Configure grid
        for i in range(3):
            stats_frame.columnconfigure(i, weight=1)
        
        # Stats cards with cyberpunk colors
        self.create_stat_card(stats_frame, "Total Clients", "0", 0, 0, "#00FFFF")  # Cyan neon
        self.create_stat_card(stats_frame, "Total Garage Spaces", "0", 0, 1, "#00BFFF")  # Deep sky blue
        self.create_stat_card(stats_frame, "Available Spaces", "0", 0, 2, "#00FF00")  # Green neon
        self.create_stat_card(stats_frame, "Active Subscriptions", "0", 1, 0, "#9370DB")  # Purple
        self.create_stat_card(stats_frame, "Paid Subscriptions", "0", 1, 1, "#00FF00")  # Green neon
        self.create_stat_card(stats_frame, "Pending Payments", "0", 1, 2, "#FF6961", clickable=True)  # Soft red - clickable
        self.create_stat_card(stats_frame, "Ending Soon (≤2 days)", "0", 2, 0, "#FFA500", clickable=True)  # Orange - clickable
        
        # Refresh button with accent style
        refresh_btn = ttk.Button(dashboard_frame, text="🔄 Refresh Dashboard", 
                                command=self.refresh_dashboard, style="Accent.TButton")
        refresh_btn.pack(pady=20)
        
        # Load initial data
        self.refresh_dashboard()
        
    def create_stat_card(self, parent, title, value, row, col, color, clickable=False):
        """Create a statistics card with cyberpunk styling"""
        # Card frame with dark background
        card = tk.Frame(parent, bg="#122130", relief=tk.FLAT, borderwidth=0)
        card.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
        
        # Inner frame with border
        inner = tk.Frame(card, bg="#122130", highlightbackground="#3E4A59", 
                        highlightthickness=1, relief=tk.FLAT)
        inner.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        title_label = tk.Label(inner, text=title, bg="#122130", fg="#AABBE0", 
                              font=("Segoe UI", 11, "bold"))
        title_label.pack(pady=(20, 5))
        
        value_label = tk.Label(inner, text=value, bg="#122130", fg=color, 
                              font=("Segoe UI", 40, "bold"))
        value_label.pack(pady=(5, 20))
        
        # Make clickable if specified
        if clickable:
            # Change cursor to hand on hover
            card.config(cursor="hand2")
            inner.config(cursor="hand2")
            title_label.config(cursor="hand2")
            value_label.config(cursor="hand2")
            
            # Add click event
            def on_click(event):
                if title == "Pending Payments":
                    self.show_pending_payments()
                elif "Ending Soon" in title:
                    self.show_ending_soon_subscriptions()
            
            card.bind("<Button-1>", on_click)
            inner.bind("<Button-1>", on_click)
            title_label.bind("<Button-1>", on_click)
            value_label.bind("<Button-1>", on_click)
            
            # Add hover effect
            def on_enter(event):
                inner.config(highlightbackground="#00FFFF", highlightthickness=2)
            
            def on_leave(event):
                inner.config(highlightbackground="#3E4A59", highlightthickness=1)
            
            for widget in [card, inner, title_label, value_label]:
                widget.bind("<Enter>", on_enter)
                widget.bind("<Leave>", on_leave)
        
        # Store reference for updating
        if not hasattr(self, 'stat_labels'):
            self.stat_labels = {}
        self.stat_labels[title] = value_label
        
    # Client methods
    def add_client(self):
        """Add a new client"""
        name = self.client_name_entry.get().strip()
        email = self.client_email_entry.get().strip()
        phone = self.client_phone_entry.get().strip()
        
        if not name or not email or not phone:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            client = self.client_service.add_client(name, email, phone)
            messagebox.showinfo("Success", f"Client '{client.name}' added successfully!")
            self.clear_client_form()
            self.refresh_clients()
            self.refresh_subscription_combos()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add client: {str(e)}")
    
    def update_client(self):
        """Update selected client"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a client to update!")
            return
        
        client_id = self.clients_tree.item(selection[0])['values'][0]
        name = self.client_name_entry.get().strip() or None
        email = self.client_email_entry.get().strip() or None
        phone = self.client_phone_entry.get().strip() or None
        
        try:
            if self.client_service.update_client(client_id, name, email, phone):
                messagebox.showinfo("Success", "Client updated successfully!")
                self.clear_client_form()
                self.refresh_clients()
                self.refresh_subscription_combos()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update client: {str(e)}")
    
    def delete_client(self):
        """Delete selected client"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a client to delete!")
            return
        
        client_id = self.clients_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this client?"):
            try:
                if self.client_service.delete_client(client_id):
                    messagebox.showinfo("Success", "Client deleted successfully!")
                    self.clear_client_form()
                    self.refresh_clients()
                    self.refresh_subscription_combos()
                    self.refresh_dashboard()  # Update dashboard
                else:
                    messagebox.showerror("Error", "Failed to delete client. May have active subscriptions.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete client: {str(e)}")
    
    def clear_client_form(self):
        """Clear client form fields"""
        self.client_name_entry.delete(0, tk.END)
        self.client_email_entry.delete(0, tk.END)
        self.client_phone_entry.delete(0, tk.END)
    
    def on_client_select(self, event):
        """Handle client selection"""
        selection = self.clients_tree.selection()
        if selection:
            values = self.clients_tree.item(selection[0])['values']
            self.client_name_entry.delete(0, tk.END)
            self.client_name_entry.insert(0, values[1])
            self.client_email_entry.delete(0, tk.END)
            self.client_email_entry.insert(0, values[2])
            self.client_phone_entry.delete(0, tk.END)
            self.client_phone_entry.insert(0, values[3])
    
    def get_selected_client_id(self):
        """Get the ID of the currently selected client"""
        selection = self.clients_tree.selection()
        if not selection:
            return None
        values = self.clients_tree.item(selection[0])['values']
        return values[0]  # ID is first column
    
    def ensure_client_documents_folder(self, client_id):
        """Create documents folder for client if it doesn't exist"""
        import os
        
        # Create main documents folder
        docs_root = os.path.join(os.path.dirname(__file__), "client_documents")
        if not os.path.exists(docs_root):
            os.makedirs(docs_root)
        
        # Create client-specific folder
        client_folder = os.path.join(docs_root, client_id)
        if not os.path.exists(client_folder):
            os.makedirs(client_folder)
        
        return client_folder
    
    def upload_client_document(self):
        """Upload a document for the selected client"""
        from tkinter import filedialog
        import shutil
        import os
        
        client_id = self.get_selected_client_id()
        if not client_id:
            messagebox.showerror("Error", "Please select a client first!")
            return
        
        # Get client info for display
        client = self.client_service.get_client_by_id(client_id)
        if not client:
            messagebox.showerror("Error", "Client not found!")
            return
        
        # Open file dialog
        file_path = filedialog.askopenfilename(
            title=f"Upload Document for {client.name}",
            filetypes=[
                ("All Files", "*.*"),
                ("PDF Files", "*.pdf"),
                ("Image Files", "*.png *.jpg *.jpeg"),
                ("Word Documents", "*.doc *.docx"),
                ("Text Files", "*.txt")
            ]
        )
        
        if not file_path:
            return  # User cancelled
        
        try:
            # Ensure client folder exists
            client_folder = self.ensure_client_documents_folder(client_id)
            
            # Copy file to client folder
            filename = os.path.basename(file_path)
            destination = os.path.join(client_folder, filename)
            
            # Check if file already exists
            if os.path.exists(destination):
                if not messagebox.askyesno("File Exists", 
                                          f"'{filename}' already exists. Overwrite?"):
                    return
            
            shutil.copy2(file_path, destination)
            messagebox.showinfo("Success", 
                              f"Document '{filename}' uploaded successfully for {client.name}!")
            self.audit_logger.log_action("DOCUMENT_UPLOADED", 
                                        f"Client: {client.name}, File: {filename}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to upload document: {str(e)}")
    
    def open_client_documents(self):
        """Open the document folder for the selected client"""
        import os
        import subprocess
        import platform
        
        client_id = self.get_selected_client_id()
        if not client_id:
            messagebox.showerror("Error", "Please select a client first!")
            return
        
        # Get client info for display
        client = self.client_service.get_client_by_id(client_id)
        if not client:
            messagebox.showerror("Error", "Client not found!")
            return
        
        try:
            # Ensure folder exists
            client_folder = self.ensure_client_documents_folder(client_id)
            
            # Open folder based on operating system
            system = platform.system()
            if system == "Darwin":  # macOS
                subprocess.Popen(["open", client_folder])
            elif system == "Windows":
                os.startfile(client_folder)
            else:  # Linux
                subprocess.Popen(["xdg-open", client_folder])
            
            self.set_status(f"Opened documents folder for {client.name}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open folder: {str(e)}")
    
    def get_client_payment_status(self, client_id):
        """Get payment status for a client (Paid, Pending, Overdue, Ending Soon, or No Subscription)"""
        from datetime import datetime, timedelta
        
        try:
            # Get all subscriptions for this client
            subscriptions = self.subscription_service.get_subscriptions_by_client(client_id)
            
            if not subscriptions:
                return "No Subscription"
            
            # Get the most recent subscription
            current_sub = subscriptions[-1]  # Assuming last one is most recent
            
            # Check subscription status with date awareness
            try:
                end_date = datetime.strptime(current_sub.end_date, "%Y-%m-%d")
                today = datetime.now()
                days_until_end = (end_date - today).days
                
                # Check if subscription is ending soon (2 days or less before end date)
                if 0 <= days_until_end <= 2:
                    if current_sub.payment_status == PaymentStatus.PAID.value:
                        return "🔔 Ending Soon"
                    elif current_sub.payment_status == PaymentStatus.PENDING.value:
                        return "⚠️ Ending + Pending"
                
                # Check if overdue
                if current_sub.payment_status == PaymentStatus.PENDING.value:
                    if end_date < today:
                        return "⚠️ Overdue"
                    else:
                        return "⏳ Pending"
                elif current_sub.payment_status == PaymentStatus.PAID.value:
                    return "✓ Paid"
                else:
                    return "❌ Not Paid"
            except:
                # If date parsing fails, just return the status
                if current_sub.payment_status == PaymentStatus.PAID.value:
                    return "✓ Paid"
                elif current_sub.payment_status == PaymentStatus.PENDING.value:
                    return "⏳ Pending"
                else:
                    return "❌ Not Paid"
        except Exception as e:
            return "Unknown"
    
    def refresh_clients(self):
        """Refresh clients list"""
        self.clients_tree.delete(*self.clients_tree.get_children())
        clients = self.client_service.get_all_clients()
        for client in clients:
            payment_status = self.get_client_payment_status(client.id)
            self.clients_tree.insert("", tk.END, values=(
                client.id, client.name, client.email, client.phone, payment_status, client.created_at
            ))
    
    def search_clients(self):
        """Search clients based on search entry"""
        search_term = self.client_search_entry.get().strip()
        self.clients_tree.delete(*self.clients_tree.get_children())
        
        if not search_term:
            # If search is empty, show all clients
            clients = self.client_service.get_all_clients()
        else:
            # Search clients
            clients = self.client_service.search_clients(search_term)
        
        for client in clients:
            payment_status = self.get_client_payment_status(client.id)
            self.clients_tree.insert("", tk.END, values=(
                client.id, client.name, client.email, client.phone, payment_status, client.created_at
            ))
        
        # Update status
        if search_term and not clients:
            messagebox.showinfo("Search Results", f"No clients found matching '{search_term}'")
    
    def clear_client_search(self):
        """Clear client search and refresh list"""
        self.client_search_entry.delete(0, tk.END)
        self.refresh_clients()
    
    # Garage methods
    def add_garage(self):
        """Add a new garage space"""
        space_number = self.garage_space_entry.get().strip()
        location = self.garage_location_entry.get().strip()
        size = self.garage_size_entry.get().strip()
        
        if not space_number or not location:
            messagebox.showerror("Error", "Space number and location are required!")
            return
        
        try:
            garage = self.garage_service.add_garage(space_number, location, size)
            messagebox.showinfo("Success", f"Garage space #{garage.space_number} added successfully!")
            self.clear_garage_form()
            self.refresh_garages()
            self.refresh_subscription_combos()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add garage: {str(e)}")
    
    def update_garage(self):
        """Update selected garage"""
        selection = self.garages_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a garage to update!")
            return
        
        garage_id = self.garages_tree.item(selection[0])['values'][0]
        space_number = self.garage_space_entry.get().strip() or None
        location = self.garage_location_entry.get().strip() or None
        size = self.garage_size_entry.get().strip() or None
        
        try:
            if self.garage_service.update_garage(garage_id, space_number, location, size):
                messagebox.showinfo("Success", "Garage space updated successfully!")
                self.clear_garage_form()
                self.refresh_garages()
                self.refresh_subscription_combos()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update garage: {str(e)}")
    
    def delete_garage(self):
        """Delete selected garage"""
        selection = self.garages_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a garage to delete!")
            return
        
        garage_id = self.garages_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this garage space?"):
            try:
                if self.garage_service.delete_garage(garage_id):
                    messagebox.showinfo("Success", "Garage space deleted successfully!")
                    self.clear_garage_form()
                    self.refresh_garages()
                    self.refresh_subscription_combos()
                    self.refresh_dashboard()  # Update dashboard
                else:
                    messagebox.showerror("Error", "Failed to delete garage. May have active subscriptions.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete garage: {str(e)}")
    
    def clear_garage_form(self):
        """Clear garage form fields"""
        self.garage_name_entry.delete(0, tk.END)
        self.garage_space_entry.delete(0, tk.END)
        self.garage_location_entry.delete(0, tk.END)
        self.garage_size_entry.delete(0, tk.END)
        self.garage_size_entry.insert(0, "1")
    
    def on_garage_select(self, event):
        """Handle garage selection"""
        selection = self.garages_tree.selection()
        if selection:
            values = self.garages_tree.item(selection[0])['values']
            self.garage_name_entry.delete(0, tk.END)
            self.garage_name_entry.insert(0, values[1])
            self.garage_space_entry.delete(0, tk.END)
            self.garage_space_entry.insert(0, values[2])
            self.garage_location_entry.delete(0, tk.END)
            self.garage_location_entry.insert(0, values[3])
            self.garage_size_entry.delete(0, tk.END)
            self.garage_size_entry.insert(0, values[4])
    
    def refresh_garages(self):
        """Refresh garages list"""
        self.garages_tree.delete(*self.garages_tree.get_children())
        garages = self.garage_service.get_all_garages()
        for garage in garages:
            status = "Occupied" if garage.is_occupied else "Available"
            assigned_to = garage.client_name if garage.client_name else "N/A"
            self.garages_tree.insert("", tk.END, values=(
                garage.id, garage.name, garage.space_number, garage.location, garage.size, status, assigned_to
            ))
    
    # Subscription methods
    def create_subscription(self):
        """Create a new subscription"""
        client_selection = self.sub_client_var.get()
        garage_selection = self.sub_garage_var.get()
        start_date = self.sub_start_date_entry.get().strip()
        end_date = self.sub_end_date_entry.get().strip()
        amount = self.sub_amount_entry.get().strip()
        payment_status = self.sub_payment_var.get()
        
        if not all([client_selection, garage_selection, start_date, end_date, amount]):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            client_id = client_selection.split(" - ")[0]
            garage_id = garage_selection.split(" - ")[0]
            amount_float = float(amount)
            
            subscription = self.subscription_service.create_subscription(
                client_id, garage_id, start_date, end_date, amount_float, payment_status
            )
            
            if subscription:
                messagebox.showinfo("Success", "Subscription created successfully!")
                self.clear_subscription_form()
                self.refresh_subscriptions()
                self.refresh_garages()
            else:
                messagebox.showerror("Error", "Failed to create subscription.")
        except ValueError:
            messagebox.showerror("Error", "Invalid amount value!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create subscription: {str(e)}")
    
    def update_subscription_status(self):
        """Update subscription payment status"""
        selection = self.subscriptions_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a subscription to update!")
            return
        
        subscription_id = self.subscriptions_tree.item(selection[0])['values'][0]
        payment_status = self.sub_payment_var.get()
        
        try:
            if self.subscription_service.update_payment_status(subscription_id, payment_status):
                messagebox.showinfo("Success", f"Payment status updated to '{payment_status}'!")
                self.refresh_subscriptions()
                self.refresh_dashboard()  # Update dashboard counts
                self.refresh_clients()  # Update client payment status
                self.set_status(f"Payment status updated to {payment_status}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update status: {str(e)}")
    
    def delete_subscription(self):
        """Delete selected subscription"""
        selection = self.subscriptions_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a subscription to delete!")
            return
        
        subscription_id = self.subscriptions_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this subscription?"):
            try:
                if self.subscription_service.delete_subscription(subscription_id):
                    messagebox.showinfo("Success", "Subscription deleted successfully!")
                    self.clear_subscription_form()
                    self.refresh_subscriptions()
                    self.refresh_garages()
                    self.refresh_dashboard()  # Update dashboard
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete subscription: {str(e)}")
    
    def generate_receipt(self):
        """Generate a receipt for the selected subscription"""
        selection = self.subscriptions_tree.selection()
        if not selection:
            messagebox.showinfo("No Selection", "Please select a subscription to generate a receipt!")
            return
        
        # Get subscription details
        subscription_id = self.subscriptions_tree.item(selection[0])['values'][0]
        subscription = self.subscription_service.get_subscription_by_id(subscription_id)
        
        if not subscription:
            messagebox.showerror("Error", "Subscription not found!")
            return
        
        # Get client details
        client = self.client_service.get_client_by_id(subscription.client_id)
        if not client:
            messagebox.showerror("Error", "Client not found!")
            return
        
        # Get garage details
        garage = self.garage_service.get_garage_by_id(subscription.garage_id)
        garage_name = garage.name if garage else "Unknown"
        garage_location = garage.location if garage else "N/A"
        
        # Generate receipt text for email/clipboard
        receipt_text = f"""PARKING LOT MANAGER - PAYMENT RECEIPT
{'=' * 60}

Receipt #: {subscription.id}
Date Issued: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}

CLIENT INFORMATION:
• Name: {client.name}
• Phone: {client.phone}
• Email: {client.email}
• Client ID: {client.id}

SUBSCRIPTION DETAILS:
• Garage: {garage_name}
• Location: {garage_location}
• Spot Number: #{subscription.spot_number if subscription.spot_number else 'N/A'}
• Period: {subscription.start_date} to {subscription.end_date}

PAYMENT INFORMATION:
• Amount: ${subscription.amount:.2f}
• Status: {subscription.payment_status.upper()}

{'=' * 60}
Thank you for your business!
For questions, please contact us with Receipt #{subscription.id}
"""
        
        # Auto-download receipt as text file in background
        try:
            # Create client-specific receipts directory
            client_docs_dir = Path("client_documents") / str(client.id) / "receipts"
            client_docs_dir.mkdir(parents=True, exist_ok=True)
            
            # Generate filename
            filename = f"receipt_{subscription.id}_{client.name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            filepath = client_docs_dir / filename
            
            # Save receipt
            with open(filepath, 'w') as f:
                f.write(receipt_text)
            
            saved_filepath = str(filepath)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save receipt: {str(e)}")
            return
        
        # Create professional receipt preview window
        receipt_window = tk.Toplevel(self.root)
        receipt_window.title("Payment Receipt")
        receipt_window.geometry("600x700")
        receipt_window.configure(bg="#FFFFFF")
        receipt_window.resizable(False, False)  # Prevent resizing
        
        # Make it modal
        receipt_window.transient(self.root)
        receipt_window.grab_set()
        
        # Main frame with border
        main_frame = tk.Frame(receipt_window, bg="#FFFFFF", relief=tk.SOLID, borderwidth=2)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Header - more compact
        header_frame = tk.Frame(main_frame, bg="#0A1B2A")
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        
        tk.Label(header_frame, text="🅿️ PARKING LOT MANAGER", 
                bg="#0A1B2A", fg="#00FFFF", 
                font=("Segoe UI", 18, "bold")).pack(pady=10)
        
        tk.Label(header_frame, text="PAYMENT RECEIPT", 
                bg="#0A1B2A", fg="#AABBE0", 
                font=("Segoe UI", 12)).pack(pady=(0, 10))
        
        # Receipt content - more compact
        content_frame = tk.Frame(main_frame, bg="#FFFFFF")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Receipt number and date
        info_frame = tk.Frame(content_frame, bg="#FFFFFF")
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(info_frame, text=f"Receipt #: {subscription.id}", 
                bg="#FFFFFF", fg="#333333", 
                font=("Courier New", 10, "bold")).pack(anchor="w")
        
        tk.Label(info_frame, text=f"Date: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", 
                bg="#FFFFFF", fg="#333333", 
                font=("Courier New", 9)).pack(anchor="w", pady=(3, 0))
        
        # Auto-saved notification
        tk.Label(info_frame, text=f"✅ Saved: client_documents/{client.id}/receipts/{filename}", 
                bg="#FFFFFF", fg="#00AA00", 
                font=("Segoe UI", 8, "italic")).pack(anchor="w", pady=(5, 0))
        
        # Divider
        tk.Frame(content_frame, bg="#CCCCCC", height=1).pack(fill=tk.X, pady=8)
        
        # Client Information Section
        tk.Label(content_frame, text="CLIENT INFORMATION", 
                bg="#FFFFFF", fg="#0A1B2A", 
                font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 6))
        
        client_info = [
            ("Name:", client.name),
            ("Phone:", client.phone),
            ("Email:", client.email),
            ("Client ID:", client.id)
        ]
        
        for label, value in client_info:
            row_frame = tk.Frame(content_frame, bg="#FFFFFF")
            row_frame.pack(fill=tk.X, pady=2)
            
            tk.Label(row_frame, text=label, 
                    bg="#FFFFFF", fg="#666666", 
                    font=("Segoe UI", 9, "bold"), width=12, anchor="w").pack(side=tk.LEFT)
            
            tk.Label(row_frame, text=value, 
                    bg="#FFFFFF", fg="#333333", 
                    font=("Segoe UI", 9)).pack(side=tk.LEFT)
        
        # Divider
        tk.Frame(content_frame, bg="#CCCCCC", height=1).pack(fill=tk.X, pady=8)
        
        # Subscription Details Section
        tk.Label(content_frame, text="SUBSCRIPTION DETAILS", 
                bg="#FFFFFF", fg="#0A1B2A", 
                font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 6))
        
        subscription_info = [
            ("Garage:", garage_name),
            ("Location:", garage_location),
            ("Spot Number:", f"#{subscription.spot_number}" if subscription.spot_number else "N/A"),
            ("Start Date:", subscription.start_date),
            ("End Date:", subscription.end_date),
        ]
        
        for label, value in subscription_info:
            row_frame = tk.Frame(content_frame, bg="#FFFFFF")
            row_frame.pack(fill=tk.X, pady=2)
            
            tk.Label(row_frame, text=label, 
                    bg="#FFFFFF", fg="#666666", 
                    font=("Segoe UI", 9, "bold"), width=12, anchor="w").pack(side=tk.LEFT)
            
            tk.Label(row_frame, text=value, 
                    bg="#FFFFFF", fg="#333333", 
                    font=("Segoe UI", 9)).pack(side=tk.LEFT)
        
        # Divider
        tk.Frame(content_frame, bg="#CCCCCC", height=1).pack(fill=tk.X, pady=8)
        
        # Payment Information Section
        tk.Label(content_frame, text="PAYMENT INFORMATION", 
                bg="#FFFFFF", fg="#0A1B2A", 
                font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 6))
        
        # Amount box - more compact
        amount_frame = tk.Frame(content_frame, bg="#F0F0F0", relief=tk.SOLID, borderwidth=1)
        amount_frame.pack(fill=tk.X, pady=6)
        
        tk.Label(amount_frame, text="Total Amount:", 
                bg="#F0F0F0", fg="#666666", 
                font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=12, pady=10)
        
        tk.Label(amount_frame, text=f"${subscription.amount:.2f}", 
                bg="#F0F0F0", fg="#00AA00", 
                font=("Segoe UI", 16, "bold")).pack(side=tk.RIGHT, padx=12, pady=10)
        
        # Payment status - more compact
        status_color = "#00AA00" if subscription.payment_status == PaymentStatus.PAID.value else "#FF6961"
        status_text = subscription.payment_status.upper()
        
        status_frame = tk.Frame(content_frame, bg=status_color)
        status_frame.pack(fill=tk.X, pady=6)
        
        tk.Label(status_frame, text=f"Status: {status_text}", 
                bg=status_color, fg="#FFFFFF", 
                font=("Segoe UI", 10, "bold")).pack(pady=8)
        
        # Footer - more compact
        tk.Frame(content_frame, bg="#CCCCCC", height=1).pack(fill=tk.X, pady=8)
        
        tk.Label(content_frame, text="Thank you for your business!", 
                bg="#FFFFFF", fg="#999999", 
                font=("Segoe UI", 9, "italic")).pack(pady=(5, 3))
        
        tk.Label(content_frame, text="Please keep this receipt for your records.", 
                bg="#FFFFFF", fg="#999999", 
                font=("Segoe UI", 8)).pack()
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg="#FFFFFF")
        button_frame.pack(pady=10)
        
        def copy_for_email():
            """Copy receipt to clipboard for email"""
            receipt_window.clipboard_clear()
            receipt_window.clipboard_append(receipt_text)
            messagebox.showinfo("Copied!", "✅ Receipt copied to clipboard!\n\nYou can now paste it into an email (Ctrl+V / Cmd+V)")
        
        def open_receipt_folder():
            """Open the client's receipts folder"""
            import subprocess
            import sys
            try:
                if sys.platform == 'darwin':  # macOS
                    subprocess.run(['open', str(client_docs_dir)])
                elif sys.platform == 'win32':  # Windows
                    subprocess.run(['explorer', str(client_docs_dir)])
                else:  # Linux
                    subprocess.run(['xdg-open', str(client_docs_dir)])
            except Exception as e:
                messagebox.showerror("Error", f"Could not open folder: {str(e)}")
        
        tk.Button(button_frame, text="📧 Copy for Email", command=copy_for_email,
                 bg="#00FFFF", fg="#0A1B2A", font=("Segoe UI", 10, "bold"),
                 padx=15, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=4)
        
        tk.Button(button_frame, text="📁 Open Folder", command=open_receipt_folder,
                 bg="#AABBE0", fg="#0A1B2A", font=("Segoe UI", 10, "bold"),
                 padx=15, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=4)
        
        tk.Button(button_frame, text="Close", command=receipt_window.destroy,
                 bg="#666666", fg="#FFFFFF", font=("Segoe UI", 10),
                 padx=15, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=4)
    
    def clear_subscription_form(self):
        """Clear subscription form fields"""
        self.sub_client_var.set("")
        self.sub_garage_var.set("")
        self.sub_spot_var.set("")
        self.sub_spot_combo['values'] = []
        self.sub_start_date_entry.delete(0, tk.END)
        self.sub_start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.sub_end_date_entry.delete(0, tk.END)
        self.sub_amount_entry.delete(0, tk.END)
        self.sub_payment_var.set(PaymentStatus.PENDING.value)
    
    def on_garage_selected(self, event=None):
        """Handle garage selection - populate available spots"""
        garage_selection = self.sub_garage_var.get()
        if not garage_selection:
            self.sub_spot_combo['values'] = []
            self.sub_spot_var.set("")
            return
        
        try:
            garage_id = garage_selection.split(" - ")[0]
            garage = self.garage_service.get_garage_by_id(garage_id)
            
            if garage:
                # Parse garage size to get total spots
                try:
                    total_spots = int(garage.size)
                except ValueError:
                    total_spots = 1
                
                # Get occupied spots
                occupied_spots = garage.occupied_spots if hasattr(garage, 'occupied_spots') else []
                
                # Generate available spots
                available_spots = [i for i in range(1, total_spots + 1) if i not in occupied_spots]
                
                if available_spots:
                    self.sub_spot_combo['values'] = available_spots
                    self.sub_spot_var.set(available_spots[0])  # Auto-select first available
                else:
                    self.sub_spot_combo['values'] = []
                    self.sub_spot_var.set("")
                    messagebox.showwarning("No Spots Available", 
                                         f"All {total_spots} spots in this garage are occupied!")
            else:
                self.sub_spot_combo['values'] = []
                self.sub_spot_var.set("")
        except Exception as e:
            print(f"Error loading spots: {e}")
            self.sub_spot_combo['values'] = []
            self.sub_spot_var.set("")
    
    def on_subscription_select(self, event):
        """Handle subscription selection"""
        selection = self.subscriptions_tree.selection()
        if selection:
            values = self.subscriptions_tree.item(selection[0])['values']
            # Updated index: Status is now at index 7 (was 6)
            self.sub_payment_var.set(values[7])
    
    def generate_payment_reminder(self):
        """Generate a friendly payment reminder email"""
        selection = self.subscriptions_tree.selection()
        if not selection:
            messagebox.showinfo("No Selection", "Please select a subscription to send a payment reminder!")
            return
        
        # Get subscription details
        subscription_id = self.subscriptions_tree.item(selection[0])['values'][0]
        subscription = self.subscription_service.get_subscription_by_id(subscription_id)
        
        if not subscription:
            messagebox.showerror("Error", "Subscription not found!")
            return
        
        # Get client details
        client = self.client_service.get_client_by_id(subscription.client_id)
        if not client:
            messagebox.showerror("Error", "Client not found!")
            return
        
        # Get garage details
        garage = self.garage_service.get_garage_by_id(subscription.garage_id)
        garage_name = garage.name if garage else "Unknown"
        garage_location = garage.location if garage else "N/A"
        
        # Calculate days until end date
        try:
            end_date = datetime.strptime(subscription.end_date, "%Y-%m-%d")
            days_remaining = (end_date - datetime.now()).days
        except:
            days_remaining = 0
        
        # Generate friendly reminder email text
        reminder_text = f"""Subject: Friendly Payment Reminder - Parking Space #{subscription.spot_number if subscription.spot_number else 'N/A'}

Dear {client.name},

We hope this message finds you well! This is a friendly reminder regarding your parking space subscription.

SUBSCRIPTION DETAILS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Garage: {garage_name}
• Location: {garage_location}
• Spot Number: #{subscription.spot_number if subscription.spot_number else 'N/A'}
• Subscription Period: {subscription.start_date} to {subscription.end_date}
• Days Remaining: {days_remaining} days

PAYMENT INFORMATION:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Amount Due: ${subscription.amount:.2f}
• Payment Status: {subscription.payment_status}
• Client ID: {client.id}

We wanted to remind you that your payment is currently showing as {subscription.payment_status.lower()}. 

If you have already made this payment, please disregard this message. Sometimes payments take a few days to process, and we may have sent this reminder before your payment was reflected in our system. We apologize for any inconvenience!

If you haven't made the payment yet, please process it at your earliest convenience to ensure uninterrupted access to your parking space.

PAYMENT METHODS:
You can make your payment by:
• Visiting our office in person
• Calling us at: [Your Phone Number]
• Online payment portal: [Your Website]

If you have any questions or concerns about your subscription or payment, please don't hesitate to reach out to us. We're here to help!

Thank you for being a valued customer!

Best regards,
Parking Lot Management Team

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Contact Information:
• Phone: {client.phone}
• Email: {client.email}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Note: This is an automated reminder. If you have already made this payment, please ignore this message.
"""
        
        # Auto-save payment reminder as text file in background
        try:
            # Create client-specific payment reminders directory
            reminders_dir = Path("client_documents") / str(client.id) / "payment_reminders"
            reminders_dir.mkdir(parents=True, exist_ok=True)
            
            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            reminder_filename = f"payment_reminder_{subscription.id}_{client.name.replace(' ', '_')}_{timestamp}.txt"
            reminder_filepath = reminders_dir / reminder_filename
            
            # Save reminder
            with open(reminder_filepath, 'w') as f:
                f.write(reminder_text)
            
            saved_reminder_path = str(reminder_filepath)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save payment reminder: {str(e)}")
            saved_reminder_path = None
        
        # Create preview window
        reminder_window = tk.Toplevel(self.root)
        reminder_window.title("Payment Reminder - Preview")
        reminder_window.geometry("700x750")
        reminder_window.resizable(False, False)
        reminder_window.configure(bg="#FFFFFF")
        
        # Center window
        reminder_window.update_idletasks()
        x = (reminder_window.winfo_screenwidth() // 2) - (700 // 2)
        y = (reminder_window.winfo_screenheight() // 2) - (750 // 2)
        reminder_window.geometry(f"+{x}+{y}")
        
        # Main frame with border
        main_frame = tk.Frame(reminder_window, bg="#FFFFFF", relief=tk.SOLID, borderwidth=2)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header_frame = tk.Frame(main_frame, bg="#FF6961")
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text="💳 PAYMENT REMINDER", 
                bg="#FF6961", fg="#FFFFFF", 
                font=("Segoe UI", 16, "bold")).pack(pady=12)
        
        tk.Label(header_frame, text=f"For: {client.name}", 
                bg="#FF6961", fg="#FFFFFF", 
                font=("Segoe UI", 11)).pack(pady=(0, 12))
        
        # Saved notification frame
        if saved_reminder_path:
            notification_frame = tk.Frame(main_frame, bg="#E8F5E9")
            notification_frame.pack(fill=tk.X, padx=15, pady=(10, 0))
            
            tk.Label(notification_frame, text=f"✅ Saved: {saved_reminder_path}", 
                    bg="#E8F5E9", fg="#2E7D32", 
                    font=("Segoe UI", 9, "italic")).pack(anchor="w", padx=10, pady=5)
        
        # Scrollable text area
        text_frame = tk.Frame(main_frame, bg="#FFFFFF")
        text_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        text_widget = tk.Text(text_frame, wrap=tk.WORD, font=("Courier", 9),
                             bg="#F9F9F9", relief=tk.FLAT, padx=10, pady=10)
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(text_frame, command=text_widget.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_widget.config(yscrollcommand=scrollbar.set)
        
        text_widget.insert("1.0", reminder_text)
        text_widget.config(state=tk.DISABLED)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg="#FFFFFF")
        button_frame.pack(pady=12)
        
        def copy_reminder():
            """Copy reminder to clipboard"""
            reminder_window.clipboard_clear()
            reminder_window.clipboard_append(reminder_text)
            messagebox.showinfo("Copied!", "✅ Payment reminder copied to clipboard!\n\nYou can now paste it into an email (Ctrl+V / Cmd+V)")
        
        def open_reminders_folder():
            """Open the client's payment reminders folder"""
            import subprocess
            import sys
            try:
                if sys.platform == 'darwin':  # macOS
                    subprocess.run(['open', str(reminders_dir)])
                elif sys.platform == 'win32':  # Windows
                    subprocess.run(['explorer', str(reminders_dir)])
                else:  # Linux
                    subprocess.run(['xdg-open', str(reminders_dir)])
            except Exception as e:
                messagebox.showerror("Error", f"Could not open folder: {str(e)}")
        
        tk.Button(button_frame, text="📧 Copy for Email", command=copy_reminder,
                 bg="#00FFFF", fg="#0A1B2A", font=("Segoe UI", 10, "bold"),
                 padx=20, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="📁 Open Folder", command=open_reminders_folder,
                 bg="#AABBE0", fg="#0A1B2A", font=("Segoe UI", 10, "bold"),
                 padx=20, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Close", command=reminder_window.destroy,
                 bg="#E0E0E0", fg="#333333", font=("Segoe UI", 10),
                 padx=20, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=5)
    
    def refresh_subscriptions(self):
        """Refresh subscriptions list"""
        self.subscriptions_tree.delete(*self.subscriptions_tree.get_children())
        
        filter_status = self.sub_filter_var.get()
        
        # Filter subscriptions by status
        if filter_status == "All":
            subscriptions = self.subscription_service.get_all_subscriptions()
        else:
            subscriptions = self.subscription_service.get_subscriptions_by_status(filter_status)
        
        for sub in subscriptions:
            # Get client and garage info
            client = self.client_service.get_client_by_id(sub.client_id)
            garage = self.garage_service.get_garage_by_id(sub.garage_id)
            
            client_name = client.name if client else "Unknown"
            garage_space = garage.space_number if garage else "Unknown"
            spot_num = sub.spot_number if sub.spot_number else "N/A"
            
            self.subscriptions_tree.insert("", tk.END, values=(
                sub.id, client_name, garage_space, spot_num, sub.start_date, 
                sub.end_date, f"${sub.amount:.2f}", sub.payment_status
            ))
    
    def refresh_subscription_combos(self):
        """Refresh client and garage combo boxes"""
        # Clients
        clients = self.client_service.get_all_clients()
        client_values = [f"{c.id} - {c.name}" for c in clients]
        self.sub_client_combo['values'] = client_values
        
        # Garages
        garages = self.garage_service.get_all_garages()
        garage_values = [f"{g.id} - Space #{g.space_number}" for g in garages]
        self.sub_garage_combo['values'] = garage_values
    
    # Dashboard methods
    def show_pending_payments(self):
        """Show a dialog with clients who have pending payments"""
        try:
            pending_subs = self.subscription_service.get_subscriptions_by_status(PaymentStatus.PENDING.value)
            
            if not pending_subs:
                messagebox.showinfo("Pending Payments", "No pending payments! All subscriptions are up to date. ✓")
                return
            
            # Create a new window
            dialog = tk.Toplevel(self.root)
            dialog.title("Pending Payments")
            dialog.geometry("1100x600")
            dialog.configure(bg="#0A1B2A")
            
            # Make it modal
            dialog.transient(self.root)
            dialog.grab_set()
            
            # Title
            title = tk.Label(dialog, text="Clients with Pending Payments", 
                           bg="#0A1B2A", fg="#00FFFF", 
                           font=("Segoe UI", 18, "bold"))
            title.pack(pady=20)
            
            # Info label
            info = tk.Label(dialog, text=f"Total Pending: {len(pending_subs)} subscription(s)", 
                          bg="#0A1B2A", fg="#AABBE0", 
                          font=("Segoe UI", 11))
            info.pack(pady=(0, 10))
            
            # Create frame for treeview
            tree_frame = ttk.Frame(dialog)
            tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
            
            # Create treeview with additional columns
            columns = ("ID", "Client", "Phone", "Email", "Garage", "Spot #", "Amount", "End Date")
            tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
            
            widths = [0, 130, 120, 180, 100, 60, 90, 100]  # ID hidden (width=0)
            for col, width in zip(columns, widths):
                tree.heading(col, text=col)
                tree.column(col, width=width)
            
            # Add scrollbar
            scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Populate data
            total_amount = 0
            for sub in pending_subs:
                client = self.client_service.get_client_by_id(sub.client_id)
                garage = self.garage_service.get_garage_by_id(sub.garage_id)
                
                client_name = client.name if client else "Unknown"
                client_phone = client.phone if client else "N/A"
                client_email = client.email if client else "N/A"
                garage_name = f"{garage.name} ({garage.space_number})" if garage else "Unknown"
                spot_num = sub.spot_number if sub.spot_number else "N/A"
                
                tree.insert("", tk.END, values=(
                    sub.id, client_name, client_phone, client_email, 
                    garage_name, spot_num, f"${sub.amount:.2f}", sub.end_date
                ))
                total_amount += sub.amount
            
            # Total amount label
            total_label = tk.Label(dialog, 
                                 text=f"Total Pending Amount: ${total_amount:.2f}", 
                                 bg="#0A1B2A", fg="#FF6961", 
                                 font=("Segoe UI", 14, "bold"))
            total_label.pack(pady=10)
            
            # Buttons frame
            btn_frame = ttk.Frame(dialog)
            btn_frame.pack(pady=10)
            
            def mark_as_paid():
                """Mark selected subscription as paid"""
                selection = tree.selection()
                if not selection:
                    messagebox.showerror("Error", "Please select a subscription to mark as paid!")
                    return
                
                subscription_id = tree.item(selection[0])['values'][0]
                client_name = tree.item(selection[0])['values'][1]
                
                if messagebox.askyesno("Confirm Payment", 
                                      f"Mark payment as PAID for {client_name}?"):
                    try:
                        if self.subscription_service.update_payment_status(subscription_id, PaymentStatus.PAID.value):
                            messagebox.showinfo("Success", f"Payment marked as PAID for {client_name}!")
                            # Remove from tree
                            tree.delete(selection[0])
                            # Update all views
                            self.refresh_dashboard()
                            self.refresh_subscriptions()
                            self.refresh_clients()  # Update client payment status
                            # If no more pending, close dialog
                            if len(tree.get_children()) == 0:
                                messagebox.showinfo("Complete", "All payments have been processed!")
                                dialog.destroy()
                        else:
                            messagebox.showerror("Error", "Failed to update payment status!")
                    except Exception as e:
                        messagebox.showerror("Error", f"Failed to update payment: {str(e)}")
            
            ttk.Button(btn_frame, text="✓ Mark as Paid", 
                      command=mark_as_paid,
                      style="Accent.TButton").pack(side=tk.LEFT, padx=5)
            
            ttk.Button(btn_frame, text="Go to Subscriptions Tab", 
                      command=lambda: [dialog.destroy(), self.notebook.select(2)]).pack(side=tk.LEFT, padx=5)
            
            ttk.Button(btn_frame, text="Close", 
                      command=dialog.destroy).pack(side=tk.LEFT, padx=5)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load pending payments: {str(e)}")
    
    def show_ending_soon_subscriptions(self):
        """Show a dialog with subscriptions ending soon (within 2 days)"""
        try:
            from datetime import datetime, timedelta
            
            all_subs = self.subscription_service.get_all_subscriptions()
            
            # Filter subscriptions ending within 2 days
            ending_soon = []
            today = datetime.now()
            
            for sub in all_subs:
                try:
                    end_date = datetime.strptime(sub.end_date, "%Y-%m-%d")
                    days_until_end = (end_date - today).days
                    if 0 <= days_until_end <= 2:
                        ending_soon.append((sub, days_until_end))
                except:
                    pass
            
            if not ending_soon:
                messagebox.showinfo("Ending Soon", "No subscriptions ending in the next 2 days!")
                return
            
            # Create a new window
            dialog = tk.Toplevel(self.root)
            dialog.title("Subscriptions Ending Soon")
            dialog.geometry("1100x600")
            dialog.configure(bg="#0A1B2A")
            
            # Make it modal
            dialog.transient(self.root)
            dialog.grab_set()
            
            # Title
            title = tk.Label(dialog, text="⚠️ Subscriptions Ending Soon (≤2 Days)", 
                           bg="#0A1B2A", fg="#FFA500", 
                           font=("Segoe UI", 18, "bold"))
            title.pack(pady=20)
            
            # Info label
            info = tk.Label(dialog, text=f"Total Ending Soon: {len(ending_soon)} subscription(s)", 
                          bg="#0A1B2A", fg="#AABBE0", 
                          font=("Segoe UI", 11))
            info.pack(pady=(0, 10))
            
            # Create frame for treeview
            tree_frame = ttk.Frame(dialog)
            tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
            
            # Create treeview
            columns = ("ID", "Client", "Phone", "Email", "Garage", "Spot #", "Days Left", "End Date", "Status")
            tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
            
            widths = [0, 130, 120, 180, 100, 60, 80, 100, 100]  # ID hidden (width=0)
            for col, width in zip(columns, widths):
                tree.heading(col, text=col)
                tree.column(col, width=width)
            
            # Add scrollbar
            scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Populate data
            for sub, days_left in ending_soon:
                client = self.client_service.get_client_by_id(sub.client_id)
                garage = self.garage_service.get_garage_by_id(sub.garage_id)
                
                client_name = client.name if client else "Unknown"
                client_phone = client.phone if client else "N/A"
                client_email = client.email if client else "N/A"
                garage_name = f"{garage.name} ({garage.space_number})" if garage else "Unknown"
                spot_num = sub.spot_number if sub.spot_number else "N/A"
                
                # Determine days left text
                if days_left == 0:
                    days_text = "Today!"
                elif days_left == 1:
                    days_text = "1 day"
                else:
                    days_text = f"{days_left} days"
                
                # Status with color indicator
                status_map = {
                    PaymentStatus.PAID.value: "✓ Paid",
                    PaymentStatus.PENDING.value: "⏳ Pending",
                    PaymentStatus.NOT_PAID.value: "❌ Not Paid"
                }
                status = status_map.get(sub.payment_status, sub.payment_status)
                
                tree.insert("", tk.END, values=(
                    sub.id, client_name, client_phone, client_email, 
                    garage_name, spot_num, days_text, sub.end_date, status
                ))
            
            # Warning label
            warning_label = tk.Label(dialog, 
                                   text="⚠️ Contact these clients to renew their subscriptions!", 
                                   bg="#0A1B2A", fg="#FFA500", 
                                   font=("Segoe UI", 12, "bold"))
            warning_label.pack(pady=10)
            
            # Buttons frame
            btn_frame = ttk.Frame(dialog)
            btn_frame.pack(pady=10)
            
            ttk.Button(btn_frame, text="Go to Subscriptions Tab", 
                      command=lambda: [dialog.destroy(), self.notebook.select(2)]).pack(side=tk.LEFT, padx=5)
            
            ttk.Button(btn_frame, text="Close", 
                      command=dialog.destroy).pack(side=tk.LEFT, padx=5)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load ending subscriptions: {str(e)}")
    
    def refresh_dashboard(self):
        """Refresh dashboard statistics"""
        try:
            from datetime import datetime, timedelta
            
            # Get counts
            clients = self.client_service.get_all_clients()
            garages = self.garage_service.get_all_garages()
            subscriptions = self.subscription_service.get_all_subscriptions()
            
            available_garages = [g for g in garages if not g.is_occupied]
            paid_subs = self.subscription_service.get_subscriptions_by_status(PaymentStatus.PAID.value)
            pending_subs = self.subscription_service.get_subscriptions_by_status(PaymentStatus.PENDING.value)
            
            # Count subscriptions ending soon (within 2 days)
            ending_soon = []
            today = datetime.now()
            for sub in subscriptions:
                try:
                    end_date = datetime.strptime(sub.end_date, "%Y-%m-%d")
                    days_until_end = (end_date - today).days
                    if 0 <= days_until_end <= 2:
                        ending_soon.append(sub)
                except:
                    pass
            
            # Update labels
            self.stat_labels["Total Clients"].config(text=str(len(clients)))
            self.stat_labels["Total Garage Spaces"].config(text=str(len(garages)))
            self.stat_labels["Available Spaces"].config(text=str(len(available_garages)))
            self.stat_labels["Active Subscriptions"].config(text=str(len(subscriptions)))
            self.stat_labels["Paid Subscriptions"].config(text=str(len(paid_subs)))
            self.stat_labels["Pending Payments"].config(text=str(len(pending_subs)))
            self.stat_labels["Ending Soon (≤2 days)"].config(text=str(len(ending_soon)))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh dashboard: {str(e)}")
    
    # ===== PROFESSIONAL FEATURES =====
    
    # Export functions
    def export_clients_csv(self):
        """Export clients to CSV"""
        try:
            clients = self.client_service.get_all_clients()
            if not clients:
                messagebox.showwarning("No Data", "No clients to export!")
                return
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfile=f"clients_{datetime.now().strftime('%Y%m%d')}.csv"
            )
            
            if filename:
                self.exporter.export_clients_to_csv(clients, filename)
                self.audit_logger.log_export("Clients CSV", len(clients))
                messagebox.showinfo("Success", f"Exported {len(clients)} clients to {Path(filename).name}")
                self.set_status(f"Exported {len(clients)} clients")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export: {str(e)}")
    
    def export_garages_csv(self):
        """Export garages to CSV"""
        try:
            garages = self.garage_service.get_all_garages()
            if not garages:
                messagebox.showwarning("No Data", "No garage spaces to export!")
                return
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfile=f"garages_{datetime.now().strftime('%Y%m%d')}.csv"
            )
            
            if filename:
                self.exporter.export_garages_to_csv(garages, filename)
                self.audit_logger.log_export("Garages CSV", len(garages))
                messagebox.showinfo("Success", f"Exported {len(garages)} garage spaces to {Path(filename).name}")
                self.set_status(f"Exported {len(garages)} garages")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export: {str(e)}")
    
    def export_subscriptions_csv(self):
        """Export subscriptions to CSV"""
        try:
            subscriptions = self.subscription_service.get_all_subscriptions()
            if not subscriptions:
                messagebox.showwarning("No Data", "No subscriptions to export!")
                return
            
            clients = self.client_service.get_all_clients()
            garages = self.garage_service.get_all_garages()
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfile=f"subscriptions_{datetime.now().strftime('%Y%m%d')}.csv"
            )
            
            if filename:
                self.exporter.export_subscriptions_to_csv(subscriptions, clients, garages, filename)
                self.audit_logger.log_export("Subscriptions CSV", len(subscriptions))
                messagebox.showinfo("Success", f"Exported {len(subscriptions)} subscriptions to {Path(filename).name}")
                self.set_status(f"Exported {len(subscriptions)} subscriptions")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export: {str(e)}")
    
    def generate_revenue_report(self):
        """Generate revenue report"""
        try:
            subscriptions = self.subscription_service.get_all_subscriptions()
            if not subscriptions:
                messagebox.showwarning("No Data", "No subscriptions for report!")
                return
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfile=f"revenue_report_{datetime.now().strftime('%Y%m%d')}.csv"
            )
            
            if filename:
                self.exporter.generate_revenue_report(subscriptions, filename)
                self.audit_logger.log_export("Revenue Report", len(subscriptions))
                messagebox.showinfo("Success", f"Revenue report generated: {Path(filename).name}")
                self.set_status("Revenue report generated")
        except Exception as e:
            messagebox.showerror("Report Error", f"Failed to generate report: {str(e)}")
    
    # Validation methods
    def add_client_validated(self):
        """Add client with validation"""
        name = self.client_name_entry.get().strip()
        email = self.client_email_entry.get().strip()
        phone = self.client_phone_entry.get().strip()
        
        # Validate name
        valid, msg = self.validator.validate_name(name)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            self.client_name_entry.focus()
            return
        
        # Validate email
        valid, msg = self.validator.validate_email(email)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            self.client_email_entry.focus()
            return
        
        # Validate phone
        valid, msg = self.validator.validate_phone(phone)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            self.client_phone_entry.focus()
            return
        
        # Format phone
        phone = self.validator.format_phone(phone)
        
        try:
            client = self.client_service.add_client(name, email, phone)
            self.audit_logger.log_client_added(client.id, client.name)
            messagebox.showinfo("Success", f"Client '{client.name}' added successfully!\nID: {client.id}")
            self.clear_client_form()
            self.refresh_clients()
            self.refresh_subscription_combos()
            self.refresh_dashboard()  # Update dashboard
            self.set_status(f"Client {client.name} added")
        except Exception as e:
            self.audit_logger.log_error("Add Client", str(e))
            messagebox.showerror("Error", f"Failed to add client: {str(e)}")
    
    def update_client_validated(self):
        """Update client with validation"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a client to update!")
            return
        
        client_id = self.clients_tree.item(selection[0])['values'][0]
        name = self.client_name_entry.get().strip()
        email = self.client_email_entry.get().strip()
        phone = self.client_phone_entry.get().strip()
        
        # Validate if provided
        if name:
            valid, msg = self.validator.validate_name(name)
            if not valid:
                messagebox.showerror("Validation Error", msg)
                return
        
        if email:
            valid, msg = self.validator.validate_email(email)
            if not valid:
                messagebox.showerror("Validation Error", msg)
                return
        
        if phone:
            valid, msg = self.validator.validate_phone(phone)
            if not valid:
                messagebox.showerror("Validation Error", msg)
                return
            phone = self.validator.format_phone(phone)
        
        try:
            if self.client_service.update_client(client_id, name or None, email or None, phone or None):
                self.audit_logger.log_client_updated(client_id)
                messagebox.showinfo("Success", "Client updated successfully!")
                self.clear_client_form()
                self.refresh_clients()
                self.refresh_subscription_combos()
                self.refresh_dashboard()  # Update dashboard
                self.set_status("Client updated")
        except Exception as e:
            self.audit_logger.log_error("Update Client", str(e))
            messagebox.showerror("Error", f"Failed to update client: {str(e)}")
    
    def add_garage_validated(self):
        """Add garage with validation"""
        name = self.garage_name_entry.get().strip() or "Unnamed Garage"
        space_number = self.garage_space_entry.get().strip()
        location = self.garage_location_entry.get().strip()
        size = self.garage_size_entry.get().strip()
        
        # Validate
        valid, msg = self.validator.validate_space_number(space_number)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            self.garage_space_entry.focus()
            return
        
        valid, msg = self.validator.validate_location(location)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            self.garage_location_entry.focus()
            return
        
        # Validate size is a positive integer
        try:
            size_int = int(size)
            if size_int < 1:
                messagebox.showerror("Validation Error", "Number of spots must be at least 1!")
                self.garage_size_entry.focus()
                return
        except ValueError:
            messagebox.showerror("Validation Error", "Number of spots must be a valid number!")
            self.garage_size_entry.focus()
            return
        
        try:
            garage = self.garage_service.add_garage(space_number, location, size, name)
            self.audit_logger.log_garage_added(garage.id, garage.space_number)
            messagebox.showinfo("Success", f"Garage '{garage.name}' - Space #{garage.space_number} with {size} spots added successfully!")
            self.clear_garage_form()
            self.refresh_garages()
            self.refresh_subscription_combos()
            self.refresh_dashboard()  # Update dashboard
            self.set_status(f"Garage {garage.name} added")
        except Exception as e:
            self.audit_logger.log_error("Add Garage", str(e))
            messagebox.showerror("Error", f"Failed to add garage: {str(e)}")
    
    def update_garage_validated(self):
        """Update garage with validation"""
        selection = self.garages_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a garage to update!")
            return
        
        garage_id = self.garages_tree.item(selection[0])['values'][0]
        name = self.garage_name_entry.get().strip()
        space_number = self.garage_space_entry.get().strip()
        location = self.garage_location_entry.get().strip()
        size = self.garage_size_entry.get().strip()
        
        # Validate if provided
        if space_number:
            valid, msg = self.validator.validate_space_number(space_number)
            if not valid:
                messagebox.showerror("Validation Error", msg)
                return
        
        if location:
            valid, msg = self.validator.validate_location(location)
            if not valid:
                messagebox.showerror("Validation Error", msg)
                return
        
        try:
            if self.garage_service.update_garage(garage_id, space_number or None, location or None, 
                                                 size, name or None):
                self.audit_logger.log_garage_updated(garage_id)
                messagebox.showinfo("Success", "Garage space updated successfully!")
                self.clear_garage_form()
                self.refresh_garages()
                self.refresh_subscription_combos()
                self.refresh_dashboard()  # Update dashboard
                self.set_status("Garage updated")
        except Exception as e:
            self.audit_logger.log_error("Update Garage", str(e))
            messagebox.showerror("Error", f"Failed to update garage: {str(e)}")
    
    def create_subscription_validated(self):
        """Create subscription with validation"""
        client_selection = self.sub_client_var.get()
        garage_selection = self.sub_garage_var.get()
        spot_number = self.sub_spot_var.get()
        start_date = self.sub_start_date_entry.get().strip()
        end_date = self.sub_end_date_entry.get().strip()
        amount = self.sub_amount_entry.get().strip()
        payment_status = self.sub_payment_var.get()
        
        # Validate
        if not client_selection or not garage_selection:
            messagebox.showerror("Validation Error", "Please select both client and garage!")
            return
        
        if not spot_number:
            messagebox.showerror("Validation Error", "Please select a spot number!")
            return
        
        valid, msg = self.validator.validate_date_range(start_date, end_date)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            return
        
        valid, msg, amount_float = self.validator.validate_amount(amount)
        if not valid:
            messagebox.showerror("Validation Error", msg)
            self.sub_amount_entry.focus()
            return
        
        try:
            client_id = client_selection.split(" - ")[0]
            garage_id = garage_selection.split(" - ")[0]
            spot_num = int(spot_number)
            
            subscription = self.subscription_service.create_subscription(
                client_id, garage_id, start_date, end_date, amount_float, spot_num, payment_status
            )
            
            if subscription:
                self.audit_logger.log_subscription_created(subscription.id, client_id, garage_id)
                messagebox.showinfo("Success", f"Subscription created successfully!\nClient assigned to Spot #{spot_num}")
                self.clear_subscription_form()
                self.refresh_subscriptions()
                self.refresh_garages()
                self.refresh_dashboard()  # Update dashboard
                self.set_status("Subscription created")
            else:
                messagebox.showerror("Error", "Failed to create subscription. The spot may already be occupied.")
        except Exception as e:
            self.audit_logger.log_error("Create Subscription", str(e))
            messagebox.showerror("Error", f"Failed to create subscription: {str(e)}")
    
    # Utility methods
    def refresh_all_data(self):
        """Refresh all data in all tabs"""
        self.refresh_clients()
        self.refresh_garages()
        self.refresh_subscriptions()
        self.refresh_subscription_combos()
        self.refresh_dashboard()
        self.set_status("All data refreshed")
    
    def format_phone_number(self, event=None):
        """Format phone number on focus out"""
        phone = self.client_phone_entry.get().strip()
        if phone:
            formatted = self.validator.format_phone(phone)
            self.client_phone_entry.delete(0, tk.END)
            self.client_phone_entry.insert(0, formatted)
    
    def update_client_id_preview(self, event=None):
        """Update client ID preview"""
        name = self.client_name_entry.get().strip()
        phone = self.client_phone_entry.get().strip()
        
        if name and phone:
            preview_id = self.client_service.generate_client_id(name, phone)
            self.client_id_preview.config(text=f"ID Preview: {preview_id}")
        else:
            self.client_id_preview.config(text="ID Preview: ----")
    
    def sort_treeview(self, tree, col, reverse):
        """Sort treeview by column"""
        items = [(tree.set(k, col), k) for k in tree.get_children('')]
        items.sort(reverse=reverse)
        
        for index, (val, k) in enumerate(items):
            tree.move(k, '', index)
        
        tree.heading(col, command=lambda: self.sort_treeview(tree, col, not reverse))
    
    def create_tooltip(self, widget, text):
        """Create a tooltip for a widget"""
        def on_enter(event):
            tooltip = tk.Toplevel()
            tooltip.wm_overrideredirect(True)
            tooltip.wm_geometry(f"+{event.x_root+10}+{event.y_root+10}")
            label = tk.Label(tooltip, text=text, background="#ffffe0", 
                           relief=tk.SOLID, borderwidth=1, font=("Arial", 9))
            label.pack()
            widget.tooltip = tooltip
        
        def on_leave(event):
            if hasattr(widget, 'tooltip'):
                widget.tooltip.destroy()
                del widget.tooltip
        
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)
    
    def show_user_guide(self):
        """Show user guide"""
        guide_text = """
PARKING LOT MANAGEMENT SYSTEM - USER GUIDE

KEYBOARD SHORTCUTS:
• F1 - Show this help
• F5 - Refresh all data
• Ctrl+E - Export clients
• Ctrl+R - Generate revenue report
• Ctrl+Q - Quit application

CLIENT MANAGEMENT:
• Client IDs are auto-generated from name and phone
• All fields are validated
• Search works across all fields
• Double-click a row to edit

GARAGE MANAGEMENT:
• Assign sizes: Small, Medium, or Large
• Filter by status or size
• Cannot delete occupied spaces

SUBSCRIPTIONS:
• Link clients to garage spaces
• Track payment status
• Filter by payment status
• Use quick date buttons for convenience

EXPORT FEATURES:
• Export data to CSV format
• Generate revenue reports
• All exports are logged

For support, contact: support@parkingmanagement.com
        """
        
        guide_window = tk.Toplevel(self.root)
        guide_window.title("User Guide")
        guide_window.geometry("600x500")
        
        text = tk.Text(guide_window, wrap=tk.WORD, padx=20, pady=20, font=("Arial", 10))
        text.insert("1.0", guide_text)
        text.config(state=tk.DISABLED)
        text.pack(fill=tk.BOTH, expand=True)
        
        ttk.Button(guide_window, text="Close", command=guide_window.destroy).pack(pady=10)
    
    def show_about(self):
        """Show about dialog"""
        about_text = f"""
Parking Lot Management System
Professional Edition v2.0

© 2025 Parking Management Solutions
All Rights Reserved

Features:
• Client Management with Smart IDs
• Garage Space Management
• Subscription Tracking
• Payment Status Monitoring
• Data Export (CSV)
• Revenue Reports
• Audit Logging
• Input Validation

Build Date: {datetime.now().strftime('%Y-%m-%d')}
        """
        messagebox.showinfo("About", about_text.strip())
    
    # Quick date helpers
    def set_today_start(self):
        """Set start date to today"""
        self.sub_start_date_entry.delete(0, tk.END)
        self.sub_start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
    
    def set_end_one_month(self):
        """Set end date to 1 month from start"""
        start = self.sub_start_date_entry.get()
        try:
            start_date = datetime.strptime(start, "%Y-%m-%d")
            end_date = start_date + timedelta(days=30)
            self.sub_end_date_entry.delete(0, tk.END)
            self.sub_end_date_entry.insert(0, end_date.strftime("%Y-%m-%d"))
        except:
            pass
    
    def set_end_three_months(self):
        """Set end date to 3 months from start"""
        start = self.sub_start_date_entry.get()
        try:
            start_date = datetime.strptime(start, "%Y-%m-%d")
            end_date = start_date + timedelta(days=90)
            self.sub_end_date_entry.delete(0, tk.END)
            self.sub_end_date_entry.insert(0, end_date.strftime("%Y-%m-%d"))
        except:
            pass
    
    # Vehicle management methods
    def add_vehicle(self):
        """Add a new vehicle"""
        client_selection = self.vehicle_client_var.get()
        if not client_selection:
            messagebox.showerror("Error", "Please select a client!")
            return
        
        client_id = client_selection.split(" - ")[0]
        plate = self.vehicle_plate_entry.get().strip()
        make = self.vehicle_make_entry.get().strip()
        model = self.vehicle_model_entry.get().strip()
        color = self.vehicle_color_entry.get().strip()
        
        if not all([plate, make, model, color]):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            vehicle = self.vehicle_service.add_vehicle(client_id, plate, make, model, color)
            messagebox.showinfo("Success", f"Vehicle {vehicle.plate_number} added successfully!")
            self.clear_vehicle_form()
            self.refresh_vehicles()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add vehicle: {str(e)}")
    
    def update_vehicle(self):
        """Update selected vehicle"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a vehicle to update!")
            return
        
        vehicle_id = self.vehicles_tree.item(selection[0])['values'][0]
        plate = self.vehicle_plate_entry.get().strip()
        make = self.vehicle_make_entry.get().strip()
        model = self.vehicle_model_entry.get().strip()
        color = self.vehicle_color_entry.get().strip()
        
        if not all([plate, make, model, color]):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            if self.vehicle_service.update_vehicle(vehicle_id, plate, make, model, color):
                messagebox.showinfo("Success", "Vehicle updated successfully!")
                self.clear_vehicle_form()
                self.refresh_vehicles()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update vehicle: {str(e)}")
    
    def delete_vehicle(self):
        """Delete selected vehicle"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a vehicle to delete!")
            return
        
        vehicle_id = self.vehicles_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this vehicle?"):
            try:
                if self.vehicle_service.delete_vehicle(vehicle_id):
                    messagebox.showinfo("Success", "Vehicle deleted successfully!")
                    self.clear_vehicle_form()
                    self.refresh_vehicles()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete vehicle: {str(e)}")
    
    def blacklist_vehicle(self):
        """Blacklist selected vehicle"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a vehicle to blacklist!")
            return
        
        vehicle_id = self.vehicles_tree.item(selection[0])['values'][0]
        reason = tk.simpledialog.askstring("Blacklist Reason", "Enter reason for blacklisting:")
        
        if reason:
            try:
                if self.vehicle_service.blacklist_vehicle(vehicle_id, reason):
                    messagebox.showinfo("Success", "Vehicle blacklisted successfully!")
                    self.refresh_vehicles()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to blacklist vehicle: {str(e)}")
    
    def unblacklist_vehicle(self):
        """Remove vehicle from blacklist"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a vehicle!")
            return
        
        vehicle_id = self.vehicles_tree.item(selection[0])['values'][0]
        
        try:
            if self.vehicle_service.unblacklist_vehicle(vehicle_id):
                messagebox.showinfo("Success", "Vehicle removed from blacklist!")
                self.refresh_vehicles()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to remove from blacklist: {str(e)}")
    
    def refresh_vehicles(self):
        """Refresh vehicles list"""
        self.vehicles_tree.delete(*self.vehicles_tree.get_children())
        
        filter_val = self.vehicle_filter_var.get()
        
        if filter_val == "Blacklisted":
            vehicles = self.vehicle_service.get_blacklisted_vehicles()
        else:
            vehicles = self.vehicle_service.get_all_vehicles()
            if filter_val == "Active":
                vehicles = [v for v in vehicles if not v.is_blacklisted]
        
        for vehicle in vehicles:
            client = self.client_service.get_client_by_id(vehicle.client_id)
            client_name = client.name if client else "Unknown"
            status = "🚫 BLACKLISTED" if vehicle.is_blacklisted else "✅ Active"
            
            self.vehicles_tree.insert("", tk.END, values=(
                vehicle.id, client_name, vehicle.plate_number, vehicle.make,
                vehicle.model, vehicle.color, status
            ))
    
    def refresh_vehicle_combos(self):
        """Refresh vehicle combo boxes"""
        clients = self.client_service.get_all_clients()
        client_list = [f"{c.id} - {c.name}" for c in clients]
        self.vehicle_client_combo['values'] = client_list
    
    def on_vehicle_select(self, event):
        """Handle vehicle selection"""
        selection = self.vehicles_tree.selection()
        if selection:
            values = self.vehicles_tree.item(selection[0])['values']
            vehicle_id = values[0]
            vehicle = self.vehicle_service.get_vehicle_by_id(vehicle_id)
            
            if vehicle:
                # Find and set client
                client = self.client_service.get_client_by_id(vehicle.client_id)
                if client:
                    self.vehicle_client_var.set(f"{client.id} - {client.name}")
                
                self.vehicle_plate_entry.delete(0, tk.END)
                self.vehicle_plate_entry.insert(0, vehicle.plate_number)
                
                self.vehicle_make_entry.delete(0, tk.END)
                self.vehicle_make_entry.insert(0, vehicle.make)
                
                self.vehicle_model_entry.delete(0, tk.END)
                self.vehicle_model_entry.insert(0, vehicle.model)
                
                self.vehicle_color_entry.delete(0, tk.END)
                self.vehicle_color_entry.insert(0, vehicle.color)
    
    def clear_vehicle_form(self):
        """Clear vehicle form"""
        self.vehicle_client_var.set("")
        self.vehicle_plate_entry.delete(0, tk.END)
        self.vehicle_make_entry.delete(0, tk.END)
        self.vehicle_model_entry.delete(0, tk.END)
        self.vehicle_color_entry.delete(0, tk.END)
    
    # Access log methods
    def log_vehicle_entry(self):
        """Log vehicle entry"""
        plate = self.log_plate_entry.get().strip().upper()
        garage_selection = self.log_garage_var.get()
        
        if not plate or not garage_selection:
            messagebox.showerror("Error", "Please enter plate number and select garage!")
            return
        
        garage_id = garage_selection.split(" - ")[0]
        
        # Check if vehicle exists
        vehicle = self.vehicle_service.get_vehicle_by_plate(plate)
        if not vehicle:
            if messagebox.askyesno("Vehicle Not Found", 
                                  f"Vehicle {plate} not registered. Check guest passes?"):
                is_valid, guest_pass = self.guest_pass_service.is_guest_pass_valid(plate)
                if not is_valid:
                    messagebox.showerror("Access Denied", "No valid guest pass found!")
                    return
                messagebox.showinfo("Guest Pass", f"Valid guest pass found for {guest_pass.guest_name}")
        else:
            # Check blacklist
            if vehicle.is_blacklisted:
                messagebox.showerror("Access Denied", 
                                   f"Vehicle is blacklisted!\nReason: {vehicle.blacklist_reason}")
                return
        
        try:
            if vehicle:
                access_log = self.access_log_service.log_entry(vehicle.id, garage_id)
                messagebox.showinfo("Success", f"Entry logged for {plate}")
            self.log_plate_entry.delete(0, tk.END)
            self.refresh_access_logs()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to log entry: {str(e)}")
    
    def log_vehicle_exit(self):
        """Log vehicle exit"""
        selection = self.logs_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select an active entry!")
            return
        
        log_id = self.logs_tree.item(selection[0])['values'][0]
        
        try:
            if self.access_log_service.log_exit(log_id):
                messagebox.showinfo("Success", "Exit logged successfully!")
                self.refresh_access_logs()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to log exit: {str(e)}")
    
    def refresh_access_logs(self):
        """Refresh access logs list"""
        self.logs_tree.delete(*self.logs_tree.get_children())
        
        logs = self.access_log_service.get_all_access_logs()
        logs.reverse()  # Show most recent first
        
        for log in logs[:100]:  # Limit to 100 most recent
            vehicle = self.vehicle_service.get_vehicle_by_id(log.vehicle_id)
            garage = self.garage_service.get_garage_by_id(log.garage_id)
            
            plate = vehicle.plate_number if vehicle else "Unknown"
            garage_name = garage.name if garage else "Unknown"
            
            entry_time = datetime.fromisoformat(log.entry_time).strftime("%Y-%m-%d %H:%M:%S")
            exit_time = datetime.fromisoformat(log.exit_time).strftime("%Y-%m-%d %H:%M:%S") if log.exit_time else "Still Parked"
            duration = f"{log.duration_minutes}" if log.duration_minutes else "-"
            status = "Completed" if log.exit_time else "🟢 Active"
            
            self.logs_tree.insert("", tk.END, values=(
                log.id, plate, garage_name, entry_time, exit_time, duration, status
            ))
    
    def filter_access_logs(self, filter_type):
        """Filter access logs"""
        self.logs_tree.delete(*self.logs_tree.get_children())
        
        if filter_type == "all":
            logs = self.access_log_service.get_all_access_logs()
        elif filter_type == "active":
            logs = self.access_log_service.get_active_entries()
        elif filter_type == "today":
            today = datetime.now().strftime("%Y-%m-%d")
            logs = self.access_log_service.get_logs_by_date_range(today, today)
        else:
            logs = []
        
        logs.reverse()
        
        for log in logs[:100]:
            vehicle = self.vehicle_service.get_vehicle_by_id(log.vehicle_id)
            garage = self.garage_service.get_garage_by_id(log.garage_id)
            
            plate = vehicle.plate_number if vehicle else "Unknown"
            garage_name = garage.name if garage else "Unknown"
            
            entry_time = datetime.fromisoformat(log.entry_time).strftime("%Y-%m-%d %H:%M:%S")
            exit_time = datetime.fromisoformat(log.exit_time).strftime("%Y-%m-%d %H:%M:%S") if log.exit_time else "Still Parked"
            duration = f"{log.duration_minutes}" if log.duration_minutes else "-"
            status = "Completed" if log.exit_time else "🟢 Active"
            
            self.logs_tree.insert("", tk.END, values=(
                log.id, plate, garage_name, entry_time, exit_time, duration, status
            ))
    
    def refresh_log_combos(self):
        """Refresh access log combo boxes"""
        garages = self.garage_service.get_all_garages()
        garage_list = [f"{g.id} - {g.name}" for g in garages]
        self.log_garage_combo['values'] = garage_list
    
    def on_log_select(self, event):
        """Handle access log selection"""
        pass
    
    # Guest pass methods
    def issue_guest_pass(self):
        """Issue a new guest pass"""
        guest_name = self.guest_name_entry.get().strip()
        guest_phone = self.guest_phone_entry.get().strip()
        plate = self.guest_plate_entry.get().strip()
        make = self.guest_vehicle_make_entry.get().strip()
        model = self.guest_vehicle_model_entry.get().strip()
        valid_from = self.guest_from_entry.get().strip()
        valid_to = self.guest_to_entry.get().strip()
        garage_selection = self.guest_garage_var.get()
        issuer_selection = self.guest_issuer_var.get()
        
        if not all([guest_name, guest_phone, plate, make, model, valid_from, valid_to, garage_selection, issuer_selection]):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        garage_id = garage_selection.split(" - ")[0]
        issuer_id = issuer_selection.split(" - ")[0]
        
        try:
            guest_pass = self.guest_pass_service.create_guest_pass(
                guest_name, guest_phone, plate, make, model,
                valid_from, valid_to, garage_id, issuer_id
            )
            messagebox.showinfo("Success", f"Guest pass issued for {guest_name}!")
            self.clear_guest_pass_form()
            self.refresh_guest_passes()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to issue guest pass: {str(e)}")
    
    def revoke_guest_pass(self):
        """Revoke selected guest pass"""
        selection = self.passes_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a guest pass to revoke!")
            return
        
        pass_id = self.passes_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Revoke", "Are you sure you want to revoke this guest pass?"):
            try:
                if self.guest_pass_service.revoke_guest_pass(pass_id):
                    messagebox.showinfo("Success", "Guest pass revoked!")
                    self.refresh_guest_passes()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to revoke pass: {str(e)}")
    
    def refresh_guest_passes(self):
        """Refresh guest passes list"""
        self.passes_tree.delete(*self.passes_tree.get_children())
        
        filter_status = self.pass_filter_var.get()
        
        passes = self.guest_pass_service.get_all_guest_passes()
        
        if filter_status != "All":
            passes = [p for p in passes if p.status == filter_status]
        
        for gpass in passes:
            garage = self.garage_service.get_garage_by_id(gpass.garage_id)
            garage_name = garage.name if garage else "Unknown"
            vehicle_info = f"{gpass.vehicle_make} {gpass.vehicle_model}"
            
            self.passes_tree.insert("", tk.END, values=(
                gpass.id, gpass.guest_name, gpass.guest_phone, gpass.vehicle_plate,
                vehicle_info, gpass.valid_from, gpass.valid_to, garage_name, gpass.status
            ))
    
    def refresh_guest_pass_combos(self):
        """Refresh guest pass combo boxes"""
        garages = self.garage_service.get_all_garages()
        garage_list = [f"{g.id} - {g.name}" for g in garages]
        self.guest_garage_combo['values'] = garage_list
        
        clients = self.client_service.get_all_clients()
        client_list = [f"{c.id} - {c.name}" for c in clients]
        self.guest_issuer_combo['values'] = client_list
    
    def on_pass_select(self, event):
        """Handle guest pass selection"""
        pass
    
    def clear_guest_pass_form(self):
        """Clear guest pass form"""
        self.guest_name_entry.delete(0, tk.END)
        self.guest_phone_entry.delete(0, tk.END)
        self.guest_plate_entry.delete(0, tk.END)
        self.guest_vehicle_make_entry.delete(0, tk.END)
        self.guest_vehicle_model_entry.delete(0, tk.END)
        self.guest_from_entry.delete(0, tk.END)
        self.guest_from_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.guest_to_entry.delete(0, tk.END)
        self.guest_to_entry.insert(0, (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"))
        self.guest_garage_var.set("")
        self.guest_issuer_var.set("")
    
    # Waitlist methods
    def add_to_waitlist(self):
        """Add client to waitlist"""
        client_selection = self.waitlist_client_var.get()
        garage_selection = self.waitlist_garage_var.get()
        priority = self.waitlist_priority_var.get()
        notes = self.waitlist_notes_entry.get().strip()
        
        if not client_selection or not garage_selection:
            messagebox.showerror("Error", "Please select client and garage!")
            return
        
        client_id = client_selection.split(" - ")[0]
        garage_id = garage_selection.split(" - ")[0]
        
        try:
            entry = self.waitlist_service.add_to_waitlist(client_id, garage_id, priority, notes)
            messagebox.showinfo("Success", "Client added to waitlist!")
            self.clear_waitlist_form()
            self.refresh_waitlist()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add to waitlist: {str(e)}")
    
    def notify_waitlist(self):
        """Notify selected waitlist entry"""
        selection = self.waitlist_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a waitlist entry!")
            return
        
        entry_id = self.waitlist_tree.item(selection[0])['values'][1]  # ID is at index 1
        
        try:
            if self.waitlist_service.notify_waitlist_entry(entry_id):
                messagebox.showinfo("Success", "Client notified!")
                self.refresh_waitlist()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to notify: {str(e)}")
    
    def assign_from_waitlist(self):
        """Assign parking space to waitlist entry"""
        selection = self.waitlist_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select a waitlist entry!")
            return
        
        entry_id = self.waitlist_tree.item(selection[0])['values'][1]
        
        if messagebox.askyesno("Confirm Assign", "Has the client been assigned a parking space?"):
            try:
                if self.waitlist_service.assign_from_waitlist(entry_id):
                    messagebox.showinfo("Success", "Client marked as assigned!")
                    self.refresh_waitlist()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to assign: {str(e)}")
    
    def refresh_waitlist(self):
        """Refresh waitlist"""
        self.waitlist_tree.delete(*self.waitlist_tree.get_children())
        
        filter_status = self.waitlist_filter_var.get()
        
        entries = self.waitlist_service.get_all_waitlist_entries()
        
        if filter_status != "All":
            entries = [e for e in entries if e.status == filter_status]
        
        # Group by garage and sort
        garage_groups = {}
        for entry in entries:
            if entry.garage_id not in garage_groups:
                garage_groups[entry.garage_id] = []
            garage_groups[entry.garage_id].append(entry)
        
        # Sort each garage group
        position = 1
        for garage_id in garage_groups:
            sorted_entries = self.waitlist_service.get_waitlist_by_garage(garage_id)
            for entry in sorted_entries:
                if filter_status == "All" or entry.status == filter_status:
                    client = self.client_service.get_client_by_id(entry.client_id)
                    garage = self.garage_service.get_garage_by_id(entry.garage_id)
                    
                    client_name = client.name if client else "Unknown"
                    garage_name = garage.name if garage else "Unknown"
                    req_date = datetime.fromisoformat(entry.requested_date).strftime("%Y-%m-%d")
                    
                    display_position = position if entry.status == "waiting" else "-"
                    
                    self.waitlist_tree.insert("", tk.END, values=(
                        display_position, entry.id, client_name, garage_name,
                        entry.priority.upper(), req_date, entry.status, entry.notes or ""
                    ))
                    
                    if entry.status == "waiting":
                        position += 1
    
    def refresh_waitlist_combos(self):
        """Refresh waitlist combo boxes"""
        clients = self.client_service.get_all_clients()
        client_list = [f"{c.id} - {c.name}" for c in clients]
        self.waitlist_client_combo['values'] = client_list
        
        garages = self.garage_service.get_all_garages()
        garage_list = [f"{g.id} - {g.name}" for g in garages]
        self.waitlist_garage_combo['values'] = garage_list
    
    def on_waitlist_select(self, event):
        """Handle waitlist selection"""
        pass
    
    def clear_waitlist_form(self):
        """Clear waitlist form"""
        self.waitlist_client_var.set("")
        self.waitlist_garage_var.set("")
        self.waitlist_priority_var.set("medium")
        self.waitlist_notes_entry.delete(0, tk.END)


def main():
    """Main entry point"""
    root = tk.Tk()
    app = ParkingLotGUI(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()
