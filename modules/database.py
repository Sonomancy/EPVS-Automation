import sqlite3
import os
import json
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path="epvs_data.db"):
        # Ensure the database is created in the parent directory of modules if not specified
        if db_path == "epvs_data.db":
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.db_path = os.path.join(base_dir, db_path)
        else:
            self.db_path = db_path
            
        self.create_tables()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def create_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Jobs table to store all scraped data for a customer/job
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT UNIQUE,
                hies_insurance_number TEXT,
                aircall_recording_url TEXT,
                aircall_phone_number TEXT,
                field_app_uid TEXT,
                tandem_uid TEXT,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()

    def save_job(self, customer_name, data):
        """
        Updates or inserts a job record.
        data: dict containing columns to update (e.g., {'hies_insurance_number': '123'})
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Check if job exists
        cursor.execute("SELECT id FROM jobs WHERE customer_name = ?", (customer_name,))
        existing_job = cursor.fetchone()
        
        if existing_job:
            # Update existing
            set_clause = ", ".join([f"{key} = ?" for key in data.keys()])
            set_clause += ", updated_at = CURRENT_TIMESTAMP"
            values = list(data.values()) + [customer_name]
            
            query = f"UPDATE jobs SET {set_clause} WHERE customer_name = ?"
            cursor.execute(query, values)
        else:
            # Insert new
            columns = ["customer_name"] + list(data.keys())
            placeholders = ", ".join(["?" for _ in columns])
            values = [customer_name] + list(data.values())
            
            query = f"INSERT INTO jobs ({', '.join(columns)}) VALUES ({placeholders})"
            cursor.execute(query, values)
            
        conn.commit()
        conn.close()
        print(f"Saved job data for '{customer_name}' to database.")

    def get_job(self, customer_name):
        conn = self.get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM jobs WHERE customer_name = ?", (customer_name,))
        row = cursor.fetchone()
        
        conn.close()
        return dict(row) if row else None

if __name__ == "__main__":
    db = DatabaseManager()
    # Test save
    db.save_job("Test User", {"hies_insurance_number": "TEST-123"})
    print(db.get_job("Test User"))
