import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import sqlite3
import os
from datetime import datetime
import shutil

# Set modern theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class BeautifulContactBook:
    def __init__(self):
        # Main window setup
        self.root = ctk.CTk()
        self.root.title("📖 Beautiful Contact Book")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Create assets directory
        self.assets_dir = "assets"
        os.makedirs(self.assets_dir, exist_ok=True)
        
        # Initialize database
        self.init_database()
        
        # Current contact tracking
        self.current_contact_id = None
        self.current_photo_path = None
        
        # Setup UI
        self.setup_ui()
        
        # Load contacts
        self.load_contacts()
        
    def setup_ui(self):
        """Create the beautiful modern interface"""
        # Main container with gradient effect
        self.main_container = ctk.CTkFrame(self.root, corner_radius=20, fg_color=("#F8F9FA", "#2B2B2B"))
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure grid layout
        self.main_container.grid_columnconfigure(1, weight=1)
        self.main_container.grid_rowconfigure(0, weight=1)
        
        # Create sidebar
        self.create_sidebar()
        
        # Create main content area
        self.create_main_content()
        
    def create_sidebar(self):
        """Create the beautiful sidebar"""
        # Sidebar frame with subtle shadow effect
        self.sidebar = ctk.CTkFrame(
            self.main_container, 
            corner_radius=15,
            width=300,
            fg_color=("white", "#1F1F1F")
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=10)
        self.sidebar.grid_propagate(False)
        
        # App title with icon
        title_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        title_frame.pack(fill="x", padx=20, pady=20)
        
        app_title = ctk.CTkLabel(
            title_frame,
            text="📖 ContactBook",
            font=ctk.CTkFont(size=24, weight="bold", family="Arial"),
            text_color=("#2C3E50", "#ECF0F1")
        )
        app_title.pack()
        
        app_subtitle = ctk.CTkLabel(
            title_frame,
            text="Your Digital Address Book",
            font=ctk.CTkFont(size=12),
            text_color=("#7F8C8D", "#BDC3C7")
        )
        app_subtitle.pack(pady=(0, 20))
        
        # Search bar
        self.search_entry = ctk.CTkEntry(
            self.sidebar,
            placeholder_text="🔍 Search contacts...",
            height=40,
            corner_radius=10
        )
        self.search_entry.pack(fill="x", padx=20, pady=(0, 10))
        self.search_entry.bind('<KeyRelease>', self.search_contacts)
        
        # Add contact button
        add_btn = ctk.CTkButton(
            self.sidebar,
            text="➕ Add New Contact",
            command=self.show_add_contact_form,
            height=45,
            corner_radius=10,
            fg_color="#27AE60",
            hover_color="#219A52",
            font=ctk.CTkFont(weight="bold")
        )
        add_btn.pack(fill="x", padx=20, pady=(0, 20))
        
        # Contacts list header
        contacts_header = ctk.CTkLabel(
            self.sidebar,
            text="CONTACTS",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=("#95A5A6", "#7F8C8D")
        )
        contacts_header.pack(anchor="w", padx=20, pady=(10, 5))
        
        # Scrollable contacts list
        self.contacts_scrollable = ctk.CTkScrollableFrame(
            self.sidebar,
            fg_color="transparent",
            height=400
        )
        self.contacts_scrollable.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Statistics at bottom
        self.create_statistics()
        
    def create_statistics(self):
        """Create statistics panel"""
        stats_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        stats_frame.pack(fill="x", side="bottom", padx=20, pady=20)
        
        # You can add contact count, recent additions etc.
        stats_label = ctk.CTkLabel(
            stats_frame,
            text="💡 Tip: Click on any contact to view details",
            font=ctk.CTkFont(size=11),
            text_color=("#95A5A6", "#7F8C8D")
        )
        stats_label.pack()
        
    def create_main_content(self):
        """Create the main content area"""
        # Main content frame
        self.content_frame = ctk.CTkFrame(
            self.main_container,
            corner_radius=15,
            fg_color=("white", "#1F1F1F")
        )
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=10)
        
        # Welcome screen by default
        self.show_welcome_screen()
        
    def show_welcome_screen(self):
        """Show welcome/empty state"""
        self.clear_content()
        
        welcome_container = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        welcome_container.pack(expand=True, fill="both")
        
        # Welcome icon
        welcome_icon = ctk.CTkLabel(
            welcome_container,
            text="👋",
            font=ctk.CTkFont(size=80)
        )
        welcome_icon.pack(pady=(100, 20))
        
        # Welcome text
        welcome_text = ctk.CTkLabel(
            welcome_container,
            text="Welcome to ContactBook",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=("#2C3E50", "#ECF0F1")
        )
        welcome_text.pack(pady=10)
        
        welcome_subtext = ctk.CTkLabel(
            welcome_container,
            text="Add your first contact to get started!\nClick 'Add New Contact' to begin.",
            font=ctk.CTkFont(size=16),
            text_color=("#7F8C8D", "#BDC3C7"),
            justify="center"
        )
        welcome_subtext.pack(pady=10)
        
    def show_add_contact_form(self):
        """Show the add contact form"""
        self.clear_content()
        
        # Header
        header_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent", height=60)
        header_frame.pack(fill="x", padx=30, pady=20)
        header_frame.grid_propagate(False)
        
        header_label = ctk.CTkLabel(
            header_frame,
            text="➕ Add New Contact",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        header_label.grid(row=0, column=0, sticky="w")
        
        back_btn = ctk.CTkButton(
            header_frame,
            text="← Back to Contacts",
            command=self.show_contacts_list,
            width=120
        )
        back_btn.grid(row=0, column=1, sticky="e")
        header_frame.grid_columnconfigure(1, weight=1)
        
        # Form container
        form_container = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        form_container.pack(fill="both", expand=True, padx=30, pady=10)
        
        # Photo upload section
        self.create_photo_section(form_container)
        
        # Contact details form
        self.create_contact_form(form_container)
        
    def create_photo_section(self, parent):
        """Create photo upload section"""
        photo_frame = ctk.CTkFrame(parent, corner_radius=15, height=200)
        photo_frame.pack(fill="x", pady=(0, 20))
        photo_frame.pack_propagate(False)
        
        # Photo container
        photo_container = ctk.CTkFrame(photo_frame, fg_color="transparent")
        photo_container.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Photo display
        self.photo_label = ctk.CTkLabel(
            photo_container,
            text="📷",
            font=ctk.CTkFont(size=40),
            width=100,
            height=100,
            corner_radius=50,
            fg_color=("#E8F4FD", "#2A3F5F")
        )
        self.photo_label.pack(pady=10)
        
        # Upload button
        upload_btn = ctk.CTkButton(
            photo_container,
            text="📁 Upload Photo",
            command=self.upload_photo,
            width=120
        )
        upload_btn.pack(pady=5)
        
        photo_note = ctk.CTkLabel(
            photo_container,
            text="Optional: Add a profile picture",
            font=ctk.CTkFont(size=12),
            text_color=("#7F8C8D", "#BDC3C7")
        )
        photo_note.pack()
        
    def create_contact_form(self, parent):
        """Create the contact details form"""
        form_frame = ctk.CTkFrame(parent, corner_radius=15)
        form_frame.pack(fill="x", pady=(0, 20))
        
        # Form fields
        fields = [
            ("👤 Name", "name", "Enter full name"),
            ("📞 Phone", "phone", "Enter phone number"),
            ("📧 Email", "email", "Enter email address"),
            ("🏢 Company", "company", "Enter company name"),
            ("📍 Address", "address", "Enter home address"),
            ("🏷️ Notes", "notes", "Add any notes...", True)  # Multiline
        ]
        
        self.form_entries = {}
        
        for i, (label, key, placeholder, *is_multiline) in enumerate(fields):
            # Label
            ctk.CTkLabel(
                form_frame,
                text=label,
                font=ctk.CTkFont(weight="bold")
            ).grid(row=i, column=0, sticky="w", padx=20, pady=15)
            
            # Entry field
            if is_multiline:
                entry = ctk.CTkTextbox(
                    form_frame,
                    height=80,
                    corner_radius=8,
                    border_width=1
                )
                entry.grid(row=i, column=1, sticky="ew", padx=20, pady=10, ipadx=5, ipady=5)
            else:
                entry = ctk.CTkEntry(
                    form_frame,
                    placeholder_text=placeholder,
                    height=40,
                    corner_radius=8,
                    border_width=1
                )
                entry.grid(row=i, column=1, sticky="ew", padx=20, pady=10, ipadx=5, ipady=5)
            
            self.form_entries[key] = entry
            
            form_frame.grid_columnconfigure(1, weight=1)
        
        # Save button
        save_btn = ctk.CTkButton(
            form_frame,
            text="💾 Save Contact",
            command=self.save_contact,
            height=50,
            corner_radius=10,
            fg_color="#27AE60",
            hover_color="#219A52",
            font=ctk.CTkFont(weight="bold", size=14)
        )
        save_btn.grid(row=len(fields), column=0, columnspan=2, pady=30, padx=20, sticky="ew")
        
    def upload_photo(self):
        """Upload and display profile photo"""
        file_path = filedialog.askopenfilename(
            title="Select Profile Photo",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")]
        )
        
        if file_path:
            try:
                # Copy photo to assets directory
                filename = f"contact_photo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                self.current_photo_path = os.path.join(self.assets_dir, filename)
                shutil.copy2(file_path, self.current_photo_path)
                
                # Display the photo
                self.display_photo(self.current_photo_path, self.photo_label)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to upload photo: {str(e)}")
                
    def display_photo(self, photo_path, label_widget, size=(100, 100)):
        """Display photo in a circular frame"""
        try:
            image = Image.open(photo_path)
            image = image.resize(size, Image.LANCZOS)
            
            # Create circular mask
            mask = Image.new('L', size, 0)
            mask_draw = ImageDraw.Draw(mask)
            mask_draw.ellipse((0, 0) + size, fill=255)
            
            # Apply circular mask
            output = Image.new('RGBA', size, (0, 0, 0, 0))
            output.paste(image, (0, 0), mask)
            
            photo_image = ImageTk.PhotoImage(output)
            label_widget.configure(image=photo_image, text="")
            label_widget.image = photo_image  # Keep reference
            
        except Exception as e:
            print(f"Error displaying photo: {e}")
            label_widget.configure(image=None, text="📷")
            
    def save_contact(self):
        """Save contact to database"""
        # Get form data
        name = self.form_entries['name'].get() if hasattr(self.form_entries['name'], 'get') else self.form_entries['name'].get("1.0", "end-1c")
        phone = self.form_entries['phone'].get() if hasattr(self.form_entries['phone'], 'get') else self.form_entries['phone'].get("1.0", "end-1c")
        email = self.form_entries['email'].get() if hasattr(self.form_entries['email'], 'get') else self.form_entries['email'].get("1.0", "end-1c")
        company = self.form_entries['company'].get() if hasattr(self.form_entries['company'], 'get') else self.form_entries['company'].get("1.0", "end-1c")
        address = self.form_entries['address'].get() if hasattr(self.form_entries['address'], 'get') else self.form_entries['address'].get("1.0", "end-1c")
        notes = self.form_entries['notes'].get("1.0", "end-1c") if hasattr(self.form_entries['notes'], 'get') else self.form_entries['notes'].get("1.0", "end-1c")
        
        if not name or not phone:
            messagebox.showerror("Error", "Name and Phone are required fields!")
            return
            
        try:
            conn = sqlite3.connect('contacts.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO contacts (name, phone, email, company, address, notes, photo_path)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (name, phone, email, company, address, notes, self.current_photo_path))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "Contact saved successfully!")
            self.current_photo_path = None
            self.show_contacts_list()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save contact: {str(e)}")
            
    def show_contacts_list(self):
        """Show the contacts list view"""
        self.clear_content()
        
        # Header
        header_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=30, pady=20)
        
        header_label = ctk.CTkLabel(
            header_frame,
            text="👥 All Contacts",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        header_label.pack(side="left")
        
        # Contacts grid
        self.create_contacts_grid()
        
    def create_contacts_grid(self):
        """Create a beautiful grid layout for contacts"""
        # Scrollable frame for contacts
        scroll_frame = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Configure grid for responsive layout
        scroll_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        # Load and display contacts
        contacts = self.get_all_contacts()
        
        for i, contact in enumerate(contacts):
            self.create_contact_card(scroll_frame, contact, i)
            
    def create_contact_card(self, parent, contact, index):
        """Create a beautiful contact card"""
        card = ctk.CTkFrame(
            parent,
            corner_radius=15,
            height=120,
            fg_color=("#F8F9FA", "#2A2A2A"),
            border_width=1,
            border_color=("#E9ECEF", "#3A3A3A")
        )
        card.grid(row=index//3, column=index%3, sticky="nsew", padx=10, pady=10)
        card.grid_propagate(False)
        
        # Contact content
        content_frame = ctk.CTkFrame(card, fg_color="transparent")
        content_frame.pack(expand=True, fill="both", padx=15, pady=15)
        
        # Photo and name row
        top_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        top_frame.pack(fill="x")
        
        # Photo
        photo_label = ctk.CTkLabel(
            top_frame,
            text="👤",
            width=40,
            height=40,
            corner_radius=20,
            fg_color=("#E8F4FD", "#2A3F5F"),
            font=ctk.CTkFont(size=14)
        )
        photo_label.pack(side="left")
        
        # Load actual photo if exists
        if contact[7]:  # photo_path
            self.display_photo(contact[7], photo_label, (40, 40))
        
        # Name
        name_label = ctk.CTkLabel(
            top_frame,
            text=contact[1],  # name
            font=ctk.CTkFont(weight="bold", size=14),
            anchor="w"
        )
        name_label.pack(side="left", padx=(10, 0), fill="x", expand=True)
        
        # Phone
        phone_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        phone_frame.pack(fill="x", pady=(8, 0))
        
        ctk.CTkLabel(
            phone_frame,
            text="📞",
            width=20
        ).pack(side="left")
        
        phone_label = ctk.CTkLabel(
            phone_frame,
            text=contact[2],  # phone
            font=ctk.CTkFont(size=12),
            anchor="w",
            text_color=("#7F8C8D", "#BDC3C7")
        )
        phone_label.pack(side="left", padx=(5, 0), fill="x", expand=True)
        
        # Action buttons
        btn_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(8, 0))
        
        view_btn = ctk.CTkButton(
            btn_frame,
            text="View",
            width=60,
            height=25,
            command=lambda c=contact: self.view_contact_details(c),
            font=ctk.CTkFont(size=10)
        )
        view_btn.pack(side="right", padx=(5, 0))
        
        # Make card clickable
        card.bind("<Button-1>", lambda e, c=contact: self.view_contact_details(c))
        for child in card.winfo_children():
            child.bind("<Button-1>", lambda e, c=contact: self.view_contact_details(c))
            
    def view_contact_details(self, contact):
        """Show detailed view of a contact"""
        self.clear_content()
        
        # Header with back button
        header_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=30, pady=20)
        
        back_btn = ctk.CTkButton(
            header_frame,
            text="← Back",
            command=self.show_contacts_list,
            width=80
        )
        back_btn.pack(side="left")
        
        # Contact details container
        details_container = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        details_container.pack(fill="both", expand=True, padx=30, pady=10)
        
        # Large photo display
        photo_frame = ctk.CTkFrame(details_container, height=200, corner_radius=20)
        photo_frame.pack(fill="x", pady=(0, 30))
        photo_frame.pack_propagate(False)
        
        large_photo_label = ctk.CTkLabel(
            photo_frame,
            text="👤",
            font=ctk.CTkFont(size=60),
            width=150,
            height=150,
            corner_radius=75
        )
        large_photo_label.place(relx=0.5, rely=0.5, anchor="center")
        
        if contact[7]:  # photo_path
            self.display_photo(contact[7], large_photo_label, (150, 150))
        
        # Contact info cards
        info_sections = [
            ("👤 Personal Info", [
                ("Name", contact[1]),
                ("Phone", contact[2]),
                ("Email", contact[3] or "Not provided")
            ]),
            ("🏢 Professional", [
                ("Company", contact[4] or "Not provided")
            ]),
            ("📍 Address", [
                ("Address", contact[5] or "Not provided")
            ]),
            ("📝 Notes", [
                ("Notes", contact[6] or "No notes")
            ])
        ]
        
        for section_title, fields in info_sections:
            self.create_info_card(details_container, section_title, fields)
            
    def create_info_card(self, parent, title, fields):
        """Create an information card"""
        card = ctk.CTkFrame(parent, corner_radius=15)
        card.pack(fill="x", pady=(0, 15))
        
        # Card header
        header = ctk.CTkFrame(card, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=15)
        
        ctk.CTkLabel(
            header,
            text=title,
            font=ctk.CTkFont(weight="bold", size=16)
        ).pack(side="left")
        
        # Fields
        for field_name, field_value in fields:
            field_frame = ctk.CTkFrame(card, fg_color="transparent")
            field_frame.pack(fill="x", padx=20, pady=5)
            
            ctk.CTkLabel(
                field_frame,
                text=field_name + ":",
                font=ctk.CTkFont(weight="bold"),
                width=80
            ).pack(side="left")
            
            ctk.CTkLabel(
                field_frame,
                text=field_value,
                anchor="w"
            ).pack(side="left", fill="x", expand=True)
            
    def search_contacts(self, event=None):
        """Search contacts by name or phone"""
        query = self.search_entry.get().lower()
        
        # Clear existing contacts
        for widget in self.contacts_scrollable.winfo_children():
            widget.destroy()
            
        if not query:
            self.load_contacts()
            return
            
        # Search in database
        conn = sqlite3.connect('contacts.db')
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM contacts 
            WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?
            ORDER BY name
        ''', (f'%{query}%', f'%{query}%', f'%{query}%'))
        
        results = cursor.fetchall()
        conn.close()
        
        # Display search results
        for i, contact in enumerate(results):
            self.create_contact_list_item(contact, i)
            
    def load_contacts(self):
        """Load all contacts into sidebar"""
        # Clear existing contacts
        for widget in self.contacts_scrollable.winfo_children():
            widget.destroy()
            
        contacts = self.get_all_contacts()
        
        for i, contact in enumerate(contacts):
            self.create_contact_list_item(contact, i)
            
    def create_contact_list_item(self, contact, index):
        """Create a contact item in the sidebar list"""
        item_frame = ctk.CTkFrame(
            self.contacts_scrollable,
            height=50,
            corner_radius=10,
            fg_color=("white", "#2A2A2A")
        )
        item_frame.pack(fill="x", pady=2)
        item_frame.pack_propagate(False)
        
        # Content
        content_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
        content_frame.pack(expand=True, fill="both", padx=10)
        
        # Small photo
        photo_label = ctk.CTkLabel(
            content_frame,
            text="👤",
            width=30,
            height=30,
            corner_radius=15,
            font=ctk.CTkFont(size=10)
        )
        photo_label.pack(side="left")
        
        if contact[7]:  # photo_path
            self.display_photo(contact[7], photo_label, (30, 30))
        
        # Name and phone
        text_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        text_frame.pack(side="left", fill="both", expand=True, padx=(10, 0))
        
        name_label = ctk.CTkLabel(
            text_frame,
            text=contact[1],
            font=ctk.CTkFont(weight="bold", size=12),
            anchor="w"
        )
        name_label.pack(fill="x")
        
        phone_label = ctk.CTkLabel(
            text_frame,
            text=contact[2],
            font=ctk.CTkFont(size=10),
            anchor="w",
            text_color=("#7F8C8D", "#BDC3C7")
        )
        phone_label.pack(fill="x")
        
        # Make clickable
        item_frame.bind("<Button-1>", lambda e, c=contact: self.view_contact_details(c))
        for child in item_frame.winfo_children():
            child.bind("<Button-1>", lambda e, c=contact: self.view_contact_details(c))
            
    def get_all_contacts(self):
        """Get all contacts from database"""
        conn = sqlite3.connect('contacts.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM contacts ORDER BY name')
        contacts = cursor.fetchall()
        conn.close()
        return contacts
        
    def init_database(self):
        """Initialize the SQLite database"""
        conn = sqlite3.connect('contacts.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT,
                company TEXT,
                address TEXT,
                notes TEXT,
                photo_path TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        
    def clear_content(self):
        """Clear the content area"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def run(self):
        """Start the application"""
        self.root.mainloop()

# Import required for photo processing
from PIL import ImageDraw

if __name__ == "__main__":
    app = BeautifulContactBook()
    app.run()