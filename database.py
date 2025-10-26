import sqlite3
import os

class ContactDatabase:
    def __init__(self):
        self.db_file = "contacts.db"
        self.init_database()
        
    def init_database(self):
        """Initialize database with enhanced schema"""
        conn = sqlite3.connect(self.db_file)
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
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create indexes for better performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_name ON contacts(name)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_phone ON contacts(phone)')
        
        conn.commit()
        conn.close()
        
    def add_contact(self, contact_data):
        """Add a new contact"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO contacts (name, phone, email, company, address, notes, photo_path)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', contact_data)
        
        contact_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return contact_id
        
    def get_all_contacts(self):
        """Get all contacts sorted by name"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM contacts ORDER BY name')
        contacts = cursor.fetchall()
        conn.close()
        return contacts
        
    def search_contacts(self, query):
        """Search contacts by name, phone, or email"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM contacts 
            WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?
            ORDER BY name
        ''', (f'%{query}%', f'%{query}%', f'%{query}%'))
        results = cursor.fetchall()
        conn.close()
        return results
        
    def delete_contact(self, contact_id):
        """Delete a contact"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
        conn.commit()
        conn.close()