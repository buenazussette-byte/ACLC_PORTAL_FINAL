from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-this-in-production'

# Database configuration
DATABASE = 'portal.db'

def get_db():
    """Get database connection"""
    try:
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn
    except sqlite3.Error as e:
        print(f"Database connection error: {e}")
        return None

def init_db():
    """Initialize database if it doesn't exist"""
    if not os.path.exists(DATABASE):
        print("Database not found. Please run setup_db.py first!")
        return False
    return True

# Helper functions - removed duplicates
def is_logged_in():
    return 'user_id' in session and 'user_type' in session

def redirect_to_dashboard():
    if session.get('user_type') == 'student':
        return redirect(url_for('student_dashboard'))
    else:
        return redirect(url_for('employee_dashboard'))

def get_student_grades(student_id):
    conn = get_db()
    if not conn:
        return []
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.subject_code, s.subject_name, s.units, s.section, e.grade, e.subject_id
        FROM enrollments e
        JOIN subjects s ON e.subject_id = s.id
        WHERE e.student_id = ?
        ORDER BY s.subject_code
    """, (student_id,))
    grades = cursor.fetchall()
    conn.close()
    return grades

def calculate_gpa(grades):
    total_points = 0
    total_units = 0
    for grade in grades:
        if grade['grade']:
            total_points += grade['grade'] * grade['units']
            total_units += grade['units']
    return round(total_points / total_units, 2) if total_units > 0 else 0

def get_all_students():
    conn = get_db()
    if not conn:
        return []
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY full_name")
    students = cursor.fetchall()
    conn.close()
    return students

def get_all_subjects():
    conn = get_db()
    if not conn:
        return []
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM subjects ORDER BY subject_code")
    subjects = cursor.fetchall()
    conn.close()
    return subjects

def update_student_grade(student_id, subject_id, grade):
    """Update a student's grade for a subject"""
    conn = get_db()
    if not conn:
        return False
    
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE enrollments 
            SET grade = ? 
            WHERE student_id = ? AND subject_id = ?
        """, (grade, student_id, subject_id))
        
        affected = cursor.rowcount
        conn.commit()
        conn.close()
        return affected > 0
    except sqlite3.Error as e:
        print(f"Error updating grade: {e}")
        conn.close()
        return False

def add_enrollment(student_id, subject_id, semester='1st Semester', school_year='2024-2025'):
    """Enroll a student in a subject"""
    conn = get_db()
    if not conn:
        return False
    
    cursor = conn.cursor()
    try:
        # Check if already enrolled
        cursor.execute("SELECT id FROM enrollments WHERE student_id = ? AND subject_id = ?", 
                       (student_id, subject_id))
        if cursor.fetchone():
            conn.close()
            return False
        
        cursor.execute("""
            INSERT INTO enrollments (student_id, subject_id, semester, school_year) 
            VALUES (?, ?, ?, ?)
        """, (student_id, subject_id, semester, school_year))
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error as e:
        print(f"Error adding enrollment: {e}")
        conn.close()
        return False

def unenroll_student(student_id, subject_id):
    """Remove a student from a subject"""
    conn = get_db()
    if not conn:
        return False
    
    cursor = conn.cursor()
    try:
        # Check if enrollment exists
        cursor.execute("SELECT id FROM enrollments WHERE student_id = ? AND subject_id = ?", 
                       (student_id, subject_id))
        if not cursor.fetchone():
            conn.close()
            return False
        
        # Delete the enrollment
        cursor.execute("DELETE FROM enrollments WHERE student_id = ? AND subject_id = ?", 
                       (student_id, subject_id))
        affected = cursor.rowcount
        conn.commit()
        conn.close()
        return affected > 0
    except sqlite3.Error as e:
        print(f"Error unenrolling student: {e}")
        conn.close()
        return False

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/auth/login/<user_type>')
def login_page(user_type):
    if user_type not in ['student', 'employee']:
        return redirect(url_for('index'))
    
    if is_logged_in():
        return redirect_to_dashboard()
    
    error = request.args.get('error')
    return render_template('auth/login.html', user_type=user_type, error=error)

@app.route('/auth/login_process', methods=['POST'])
def login_process():
    user_type = request.form.get('user_type')
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    
    print("\n" + "=" * 60)
    print("LOGIN ATTEMPT")
    print(f"Type: {user_type}")
    print(f"Username: {username}")
    print(f"Password entered: {password}")
    print("=" * 60)
    
    if not username or not password:
        return redirect(url_for('login_page', user_type=user_type, error='missing'))
    
    conn = get_db()
    if not conn:
        print("❌ Database connection failed!")
        return redirect(url_for('login_page', user_type=user_type, error='database'))
    
    cursor = conn.cursor()
    
    try:
        if user_type == 'student':
            cursor.execute("SELECT * FROM students WHERE usn = ?", (username,))
            print(f"Searching for student with USN: {username}")
        else:
            cursor.execute("SELECT * FROM employees WHERE email = ?", (username,))
            print(f"Searching for employee with email: {username}")
        
        user = cursor.fetchone()
        
        if user:
            print(f"✅ User found: {user['full_name']}")
            print(f"Password hash from DB: {user['password'][:50]}...")
            
            # Verify password
            try:
                is_valid = check_password_hash(user['password'], password)
                print(f"Password verification result: {is_valid}")
                
                if is_valid:
                    print("✅ Login successful!")
                    session['user_id'] = user['id']
                    session['user_type'] = user_type
                    session['user_name'] = user['full_name']
                    session['user_email'] = user['email']
                    
                    conn.close()
                    
                    if user_type == 'student':
                        return redirect(url_for('student_dashboard'))
                    else:
                        return redirect(url_for('employee_dashboard'))
                else:
                    print("❌ Password verification FAILED")
            except Exception as e:
                print(f"❌ Error verifying password: {e}")
                print("   This might be due to incorrect password hashing during setup")
        else:
            print(f"❌ User NOT found: {username}")
            print("   Check if the USN/email exists in the database")
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
    finally:
        conn.close()
    
    return redirect(url_for('login_page', user_type=user_type, error='invalid'))

@app.route('/student/dashboard') 
def student_dashboard():
    if not is_logged_in() or session.get('user_type') != 'student':
        return redirect(url_for('login_page', user_type='student'))
    
    student_id = session['user_id']
    grades = get_student_grades(student_id) 
    gpa = calculate_gpa(grades)
    
    conn = get_db()
    if not conn:
        flash("Database connection error", "error")
        return redirect(url_for('logout'))
    
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    conn.close()
    
    if not student:
        flash("Student not found", "error")
        return redirect(url_for('logout'))
    
    return render_template('student/dashboard.html', 
                         student=student, 
                         grades=grades, 
                         gpa=gpa)

@app.route('/employee/dashboard', methods=['GET', 'POST'])
def employee_dashboard():
    if not is_logged_in() or session.get('user_type') != 'employee':
        return redirect(url_for('login_page', user_type='employee'))
    
    success = None
    error = None
    
    # Get course filter from URL parameters
    selected_course = request.args.get('course_filter', 'all')
    
    if request.method == 'POST':
        if 'update_grade' in request.form:
            student_id = request.form.get('student_id')
            subject_id = request.form.get('subject_id')
            grade = request.form.get('grade')
            
            if update_student_grade(student_id, subject_id, grade):
                success = "Grade updated successfully!"
            else:
                error = "Failed to update grade."
        
        elif 'unenroll_student' in request.form:
            student_id = request.form.get('student_id')
            subject_id = request.form.get('subject_id') 
             
            if unenroll_student(student_id, subject_id):
                success = "Student unenrolled successfully!"
            else:
                error = "Failed to unenroll student."
        
        elif 'enroll_student' in request.form:
            student_id = request.form.get('student_id')
            subject_id = request.form.get('subject_id')
            
            if add_enrollment(student_id, subject_id):
                success = "Student enrolled successfully!"
            else:
                error = "Failed to enroll student. Student may already be enrolled."
    
    # Get all students
    all_students = get_all_students()
    
    # Filter students by course if selected
    if selected_course != 'all':
        students = [s for s in all_students if s['program'] == selected_course]
    else:
        students = all_students
    
    
    # Calculate course counts
    course_counts = {
        'BSIT': len([s for s in all_students if s['program'] == 'BSIT']),
        'BSCS': len([s for s in all_students if s['program'] == 'BSCS']),
        'BSBA': len([s for s in all_students if s['program'] == 'BSBA']),
        'BSA': len([s for s in all_students if s['program'] == 'BSA']),
        'BSHM': len([s for s in all_students if s['program'] == 'BSHM']) 
    }
    
    subjects = get_all_subjects()
    
    student_grades = {}
    for student in students:
        student_grades[student['id']] = get_student_grades(student['id'])
    
    return render_template('employee/dashboard.html',
                         students=students,
                         all_students_count=len(all_students),
                         subjects=subjects,
                         student_grades=student_grades,
                         selected_course=selected_course,
                         course_counts=course_counts,
                         success=success,
                         error=error)

@app.route('/auth/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    if init_db():
        print("Starting Flask application...")
        print("Access the application at: http://127.0.0.1:8080")
        app.run(debug=True, host='127.0.0.1', port=8080)
    else:
        print("Database not found!")
        print("Please run: python setup_db.py first!") 