import os
import django
from django.db import connection

# Change this line in force_sync.py
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tetso_grievance.settings')
django.setup()

def sync():
    with connection.cursor() as cursor:
        # 1. Drop the old table if it exists
        cursor.execute("DROP TABLE IF EXISTS grievances_grievance;")
        
        # 2. Manually create the table with the exact columns needed
        cursor.execute("""
            CREATE TABLE grievances_grievance (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ticket_id VARCHAR(20) UNIQUE,
                student_uid VARCHAR(128) NOT NULL,
                student_name VARCHAR(255) NOT NULL,
                student_email VARCHAR(254) NOT NULL,
                category VARCHAR(100) NOT NULL,
                subject VARCHAR(255) NOT NULL,
                description TEXT NOT NULL,
                attached_image LONGTEXT NULL,
                status VARCHAR(50) NOT NULL,
                created_at DATETIME(6) NOT NULL,
                updated_at DATETIME(6) NOT NULL
            );
        """)
        print("\n✅ SUCCESS: Table created manually in MySQL!")

if __name__ == "__main__":
    sync()