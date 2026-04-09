import sqlite3

conn = sqlite3.connect('portal.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("=" * 60)
print("CHECKING ENROLLMENTS")
print("=" * 60)

# Check all students
cursor.execute("SELECT id, usn, full_name, program FROM students")
students = cursor.fetchall()

for student in students:
    print(f"\n📚 Student: {student['full_name']} ({student['usn']})")
    
    # Check enrollments
    cursor.execute("""
        SELECT s.subject_code, s.subject_name, s.units, e.semester 
        FROM enrollments e
        JOIN subjects s ON e.subject_id = s.id
        WHERE e.student_id = ?
    """, (student['id'],))
    
    enrollments = cursor.fetchall()
    
    if enrollments:
        print(f"   ✅ Enrolled in {len(enrollments)} subjects:")
        for enrollment in enrollments:
            print(f"      - {enrollment['subject_code']}: {enrollment['subject_name']}")
    else:
        print(f"   ❌ NO ENROLLMENTS FOUND!")

print("\n" + "=" * 60)
conn.close()