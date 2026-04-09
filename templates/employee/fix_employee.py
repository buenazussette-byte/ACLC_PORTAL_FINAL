from werkzeug.security import generate_password_hash
import sqlite3

# Connect to database
conn = sqlite3.connect('portal.db')
cursor = conn.cursor()

print("Fixing employee data...")

# First, clear existing employees
cursor.execute("DELETE FROM employees")
print("✅ Cleared existing employees")

# Add employees with correct passwords
employees = [
    ('ruth.gomez@aclc.edu.ph', 'Ruth Gomez', generate_password_hash('ruthgomez123'), 'Faculty'),
    ('johncarlo@aclc.edu.ph', 'John Carlo', generate_password_hash('johncarlo456'), 'Staff')
]

for email, full_name, password, position in employees:
    cursor.execute("""
        INSERT INTO employees (email, full_name, password, position) 
        VALUES (?, ?, ?, ?)
    """, (email, full_name, password, position))
    print(f"✅ Added: {email} with password '{full_name.split()[0].lower()}123'")

conn.commit()
print("\n✅ All employees added successfully!")

# Verify
cursor.execute("SELECT email, full_name FROM employees")
print("\nCurrent employees in database:")
for row in cursor.fetchall():
    print(f"  - {row[0]} ({row[1]})")

conn.close() 