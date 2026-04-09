from werkzeug.security import check_password_hash
import sqlite3

# Connect to database
conn = sqlite3.connect('portal.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("=" * 60)
print("CHECKING EMPLOYEE DATA")
print("=" * 60)

# Check employees table
cursor.execute("SELECT * FROM employees")
employees = cursor.fetchall()

if not employees:
    print("❌ No employees found in database!")
    print("\nLet's add employees...")
    
    from werkzeug.security import generate_password_hash
    
    # Add employees
    employees_to_add = [
        ('ruth.gomez@aclc.edu.ph', 'Ruth Gomez', generate_password_hash('ruthgomez123'), 'Faculty'),
        ('johncarlo@aclc.edu.ph', 'John Carlo', generate_password_hash('johncarlo456'), 'Staff')
    ]
    
    for email, name, password, position in employees_to_add:
        cursor.execute("""
            INSERT INTO employees (email, full_name, password, position) 
            VALUES (?, ?, ?, ?)
        """, (email, name, password, position))
    
    conn.commit()
    print("✅ Employees added successfully!")
    
    # Fetch again
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

# Display employee data
for emp in employees:
    print(f"\n📧 Email: {emp['email']}")
    print(f"   Name: {emp['full_name']}")
    print(f"   Position: {emp['position']}")
    print(f"   Password Hash: {emp['password'][:50]}...")
    
    # Test password
    if 'ruth' in emp['email']:
        test_password = 'ruthgomez123'
    else:
        test_password = 'johncarlo456'
    
    is_valid = check_password_hash(emp['password'], test_password)
    print(f"   Password '{test_password}' valid: {is_valid}")

print("\n" + "=" * 60)
conn.close() 