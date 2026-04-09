import sqlite3
from werkzeug.security import generate_password_hash
import os

# Database file path
DB_PATH = 'portal.db'

# Remove existing database if it exists 
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
    print("Removed existing database")

# Connect to SQLite database (creates it if doesn't exist)
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usn TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL,   
    program TEXT NOT NULL,
    year_level INTEGER NOT NULL,
    section TEXT NOT NULL DEFAULT 'A',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    password TEXT NOT NULL,
    position TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')

# Modified subjects table to include subject_program field (required by the app)
cursor.execute('''
CREATE TABLE IF NOT EXISTS subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_code TEXT UNIQUE NOT NULL,
    subject_name TEXT NOT NULL,
    units INTEGER NOT NULL,
    section TEXT NOT NULL,
    subject_program TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS enrollments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    subject_id INTEGER NOT NULL,
    grade REAL DEFAULT NULL,
    semester TEXT NOT NULL,
    school_year TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
    UNIQUE(student_id, subject_id)
)
''')

print("✅ Tables created successfully")

# Only BSIT subjects - 4 subjects per year level, with section A and B per year
subjects = [
    # ========== BS INFORMATION TECHNOLOGY (BSIT) - Year 1 ==========
    # Section A Subjects
    ('IT101', 'Introduction to Computing', 3, 'A', 'BSIT'),
    ('IT102', 'Computer Programming 1', 3, 'A', 'BSIT'),
    ('IT103', 'Discrete Mathematics', 3, 'A', 'BSIT'),
    ('IT104', 'Digital Logic Design', 4, 'A', 'BSIT'),
    
    # Section B Subjects (same subjects, different section)
    ('IT101B', 'Introduction to Computing', 3, 'B', 'BSIT'),
    ('IT102B', 'Computer Programming 1', 3, 'B', 'BSIT'),
    ('IT103B', 'Discrete Mathematics', 3, 'B', 'BSIT'),
    ('IT104B', 'Digital Logic Design', 4, 'B', 'BSIT'),
    
    # BSIT - Year 2
    # Section A Subjects
    ('IT201', 'Data Structures and Algorithms', 3, 'A', 'BSIT'),
    ('IT202', 'Object-Oriented Programming', 3, 'A', 'BSIT'),
    ('IT203', 'Database Management Systems', 3, 'A', 'BSIT'),
    ('IT204', 'Networking 1', 4, 'A', 'BSIT'),
    
    # Section B Subjects
    ('IT201B', 'Data Structures and Algorithms', 3, 'B', 'BSIT'),
    ('IT202B', 'Object-Oriented Programming', 3, 'B', 'BSIT'),
    ('IT203B', 'Database Management Systems', 3, 'B', 'BSIT'),
    ('IT204B', 'Networking 1', 4, 'B', 'BSIT'),
    
    # BSIT - Year 3
    # Section A Subjects
    ('IT301', 'Web Development', 3, 'A', 'BSIT'),
    ('IT302', 'Mobile Application Development', 3, 'A', 'BSIT'),
    ('IT303', 'System Analysis and Design', 3, 'A', 'BSIT'),
    ('IT304', 'Information Assurance and Security', 3, 'A', 'BSIT'),
    
    # Section B Subjects
    ('IT301B', 'Web Development', 3, 'B', 'BSIT'),
    ('IT302B', 'Mobile Application Development', 3, 'B', 'BSIT'),
    ('IT303B', 'System Analysis and Design', 3, 'B', 'BSIT'),
    ('IT304B', 'Information Assurance and Security', 3, 'B', 'BSIT'),
    
    # BSIT - Year 4
    # Section A Subjects
    ('IT401', 'Capstone Project 1', 3, 'A', 'BSIT'),
    ('IT402', 'Capstone Project 2', 3, 'A', 'BSIT'),
    ('IT403', 'Internship', 5, 'A', 'BSIT'),
    ('IT404', 'IT Elective 3', 3, 'A', 'BSIT'),
    
    # Section B Subjects
    ('IT401B', 'Capstone Project 1', 3, 'B', 'BSIT'),
    ('IT402B', 'Capstone Project 2', 3, 'B', 'BSIT'),
    ('IT403B', 'Internship', 5, 'B', 'BSIT'),
    ('IT404B', 'IT Elective 3', 3, 'B', 'BSIT'),
]
 
cursor.executemany('''
    INSERT OR IGNORE INTO subjects (subject_code, subject_name, units, section, subject_program) 
    VALUES (?, ?, ?, ?, ?)
''', subjects)
print("✅ Subjects inserted")

# Insert BSIT students only - 2 sections per year, 5 students per section
# Total: 4 years × 2 sections × 5 students = 40 students

students_bsit = [
    # ========== YEAR 1 - SECTION A (5 students) ==========
    ('25260032532', 'LeBron R. James', 'lebron.james@aclc.edu.ph', generate_password_hash('james123'), 'BSIT', 1, 'A'),
    ('25260032533', 'Stephen W. Curry', 'stephen.curry@aclc.edu.ph', generate_password_hash('curry456'), 'BSIT', 1, 'A'),
    ('25260032534', 'Kevin W. Durant', 'kevin.durant@aclc.edu.ph', generate_password_hash('durant789'), 'BSIT', 1, 'A'),
    ('25260032535', 'Giannis S. Antetokounmpo', 'giannis.antetokounmpo@aclc.edu.ph', generate_password_hash('antetokounmpo123'), 'BSIT', 1, 'A'),
    ('25260032536', 'Luka M. Doncic', 'luka.doncic@aclc.edu.ph', generate_password_hash('doncic456'), 'BSIT', 1, 'A'),
    
    # ========== YEAR 1 - SECTION B (5 students) ==========
    ('25260032537', 'Nikola J. Jokic', 'nikola.jokic@aclc.edu.ph', generate_password_hash('jokic789'), 'BSIT', 1, 'B'),
    ('25260032538', 'Joel H. Embiid', 'joel.embiid@aclc.edu.ph', generate_password_hash('embiid123'), 'BSIT', 1, 'B'),
    ('25260032539', 'Jayson C. Tatum', 'jayson.tatum@aclc.edu.ph', generate_password_hash('tatum456'), 'BSIT', 1, 'B'),
    ('25260032540', 'Devin A. Booker', 'devin.booker@aclc.edu.ph', generate_password_hash('booker789'), 'BSIT', 1, 'B'),
    ('25260032541', 'Anthony M. Davis', 'anthony.davis@aclc.edu.ph', generate_password_hash('davis123'), 'BSIT', 1, 'B'),
    
    # ========== YEAR 2 - SECTION A (5 students) ==========
    ('25260032542', 'Kawhi A. Leonard', 'kawhi.leonard@aclc.edu.ph', generate_password_hash('leonard456'), 'BSIT', 2, 'A'),
    ('25260032543', 'Jimmy B. Butler', 'jimmy.butler@aclc.edu.ph', generate_password_hash('butler789'), 'BSIT', 2, 'A'),
    ('25260032544', 'Damian L. Lillard', 'damian.lillard@aclc.edu.ph', generate_password_hash('lillard123'), 'BSIT', 2, 'A'),
    ('25260032545', 'Kyrie A. Irving', 'kyrie.irving@aclc.edu.ph', generate_password_hash('irving456'), 'BSIT', 2, 'A'),
    ('25260032546', 'James E. Harden', 'james.harden@aclc.edu.ph', generate_password_hash('harden789'), 'BSIT', 2, 'A'),
    
    # ========== YEAR 2 - SECTION B (5 students) ==========
    ('25260032547', 'Russell W. Westbrook', 'russell.westbrook@aclc.edu.ph', generate_password_hash('westbrook123'), 'BSIT', 2, 'B'),
    ('25260032548', 'Chris E. Paul', 'chris.paul@aclc.edu.ph', generate_password_hash('paul456'), 'BSIT', 2, 'B'),
    ('25260032549', 'Zion L. Williamson', 'zion.williamson@aclc.edu.ph', generate_password_hash('williamson789'), 'BSIT', 2, 'B'),
    ('25260032550', 'Ja T. Morant', 'ja.morant@aclc.edu.ph', generate_password_hash('morant123'), 'BSIT', 2, 'B'),
    ('25260032551', 'Trae N. Young', 'trae.young@aclc.edu.ph', generate_password_hash('young456'), 'BSIT', 2, 'B'),
    
    # ========== YEAR 3 - SECTION A (5 students) ==========
    ('25260032552', 'Michael J. Jordan', 'michael.jordan@aclc.edu.ph', generate_password_hash('jordan789'), 'BSIT', 3, 'A'),
    ('25260032553', 'Kobe B. Bryant', 'kobe.bryant@aclc.edu.ph', generate_password_hash('bryant123'), 'BSIT', 3, 'A'),
    ('25260032554', 'Magic E. Johnson', 'magic.johnson@aclc.edu.ph', generate_password_hash('johnson456'), 'BSIT', 3, 'A'),
    ('25260032555', 'Larry J. Bird', 'larry.bird@aclc.edu.ph', generate_password_hash('bird789'), 'BSIT', 3, 'A'),
    ('25260032556', 'Shaquille R. ONeal', 'shaquille.oneal@aclc.edu.ph', generate_password_hash('oneal123'), 'BSIT', 3, 'A'),
    
    # ========== YEAR 3 - SECTION B (5 students) ==========
    ('25260032557', 'Tim T. Duncan', 'tim.duncan@aclc.edu.ph', generate_password_hash('duncan456'), 'BSIT', 3, 'B'),
    ('25260032558', 'Hakeem A. Olajuwon', 'hakeem.olajuwon@aclc.edu.ph', generate_password_hash('olajuwon789'), 'BSIT', 3, 'B'),
    ('25260032559', 'Dirk W. Nowitzki', 'dirk.nowitzki@aclc.edu.ph', generate_password_hash('nowitzki123'), 'BSIT', 3, 'B'),
    ('25260032560', 'Charles W. Barkley', 'charles.barkley@aclc.edu.ph', generate_password_hash('barkley456'), 'BSIT', 3, 'B'),
    ('25260032561', 'Scottie M. Pippen', 'scottie.pippen@aclc.edu.ph', generate_password_hash('pippen789'), 'BSIT', 3, 'B'),
    
    # ========== YEAR 4 - SECTION A (5 students) ==========
    ('25260032562', 'John H. Stockton', 'john.stockton@aclc.edu.ph', generate_password_hash('stockton123'), 'BSIT', 4, 'A'),
    ('25260032563', 'Karl A. Malone', 'karl.malone@aclc.edu.ph', generate_password_hash('malone456'), 'BSIT', 4, 'A'),
    ('25260032564', 'David M. Robinson', 'david.robinson@aclc.edu.ph', generate_password_hash('robinson789'), 'BSIT', 4, 'A'),
    ('25260032565', 'Isiah L. Thomas', 'isiah.thomas@aclc.edu.ph', generate_password_hash('thomas123'), 'BSIT', 4, 'A'),
    ('25260032566', 'Patrick A. Ewing', 'patrick.ewing@aclc.edu.ph', generate_password_hash('ewing456'), 'BSIT', 4, 'A'),
    
    # ========== YEAR 4 - SECTION B (5 students) ==========
    ('25260032567', 'Kevin M. Garnett', 'kevin.garnett@aclc.edu.ph', generate_password_hash('garnett789'), 'BSIT', 4, 'B'),
    ('25260032568', 'Allen E. Iverson', 'allen.iverson@aclc.edu.ph', generate_password_hash('iverson123'), 'BSIT', 4, 'B'),
    ('25260032569', 'Steve J. Nash', 'steve.nash@aclc.edu.ph', generate_password_hash('nash456'), 'BSIT', 4, 'B'),
    ('25260032570', 'Jason F. Kidd', 'jason.kidd@aclc.edu.ph', generate_password_hash('kidd789'), 'BSIT', 4, 'B'),
    ('25260032571', 'Ray A. Allen', 'ray.allen@aclc.edu.ph', generate_password_hash('allen123'), 'BSIT', 4, 'B'),
]

# Insert only BSIT students (other programs left blank)
cursor.executemany('''
    INSERT OR IGNORE INTO students (usn, full_name, email, password, program, year_level, section) 
    VALUES (?, ?, ?, ?, ?, ?, ?)
''', students_bsit)
print("✅ BSIT Students inserted (40 students)")

# Insert sample employees 
employees = [
    ('ruth.gomez@aclc.edu.ph', 'Mary Ruth C. Gomez', generate_password_hash('ruthgomez123'), 'Faculty'),
    ('johncarlo@aclc.edu.ph', 'John Carlo W. Yolo', generate_password_hash('johncarlo456'), 'Staff'),
    ('gretchy.kim@aclc.edu.ph', 'Gretchy V. Kim', generate_password_hash('gretchy789'), 'Administrator') 
]

cursor.executemany('''
    INSERT OR IGNORE INTO employees (email, full_name, password, position) 
    VALUES (?, ?, ?, ?)
''', employees)
print("✅ Employees inserted")  

# Insert sample enrollments following the format for each student
# Get student IDs
cursor.execute("SELECT id, usn, full_name, year_level, section FROM students")
students_data = cursor.fetchall()

# Create dictionary for student lookup by USN
student_dict = {}
for student in students_data:
    student_dict[student[1]] = {
        'id': student[0],
        'full_name': student[2],
        'year_level': student[3],
        'section': student[4]
    }

# Get subject IDs
cursor.execute("SELECT id, subject_code, section, subject_program FROM subjects")
subjects_data = cursor.fetchall()

# Create subject lookup dictionary
subject_lookup = {}
for subject in subjects_data:
    subject_id, subject_code, section, program = subject
    subject_lookup[(program, subject_code, section)] = subject_id

enrollments = []

# ========== YEAR 1 - SECTION A ENROLLMENTS ==========
# LeBron R. James
if '25260032532' in student_dict:
    enrollments.extend([
        (student_dict['25260032532']['id'], subject_lookup[('BSIT', 'IT101', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032532']['id'], subject_lookup[('BSIT', 'IT102', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032532']['id'], subject_lookup[('BSIT', 'IT103', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032532']['id'], subject_lookup[('BSIT', 'IT104', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Stephen W. Curry
if '25260032533' in student_dict:
    enrollments.extend([
        (student_dict['25260032533']['id'], subject_lookup[('BSIT', 'IT101', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032533']['id'], subject_lookup[('BSIT', 'IT102', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032533']['id'], subject_lookup[('BSIT', 'IT103', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032533']['id'], subject_lookup[('BSIT', 'IT104', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Kevin W. Durant
if '25260032534' in student_dict:
    enrollments.extend([
        (student_dict['25260032534']['id'], subject_lookup[('BSIT', 'IT101', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032534']['id'], subject_lookup[('BSIT', 'IT102', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032534']['id'], subject_lookup[('BSIT', 'IT103', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032534']['id'], subject_lookup[('BSIT', 'IT104', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Giannis S. Antetokounmpo
if '25260032535' in student_dict:
    enrollments.extend([
        (student_dict['25260032535']['id'], subject_lookup[('BSIT', 'IT101', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032535']['id'], subject_lookup[('BSIT', 'IT102', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032535']['id'], subject_lookup[('BSIT', 'IT103', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032535']['id'], subject_lookup[('BSIT', 'IT104', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Luka M. Doncic
if '25260032536' in student_dict:
    enrollments.extend([
        (student_dict['25260032536']['id'], subject_lookup[('BSIT', 'IT101', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032536']['id'], subject_lookup[('BSIT', 'IT102', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032536']['id'], subject_lookup[('BSIT', 'IT103', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032536']['id'], subject_lookup[('BSIT', 'IT104', 'A')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 1 - SECTION B ENROLLMENTS ==========
# Nikola J. Jokic
if '25260032537' in student_dict:
    enrollments.extend([
        (student_dict['25260032537']['id'], subject_lookup[('BSIT', 'IT101B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032537']['id'], subject_lookup[('BSIT', 'IT102B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032537']['id'], subject_lookup[('BSIT', 'IT103B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032537']['id'], subject_lookup[('BSIT', 'IT104B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Joel H. Embiid
if '25260032538' in student_dict:
    enrollments.extend([
        (student_dict['25260032538']['id'], subject_lookup[('BSIT', 'IT101B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032538']['id'], subject_lookup[('BSIT', 'IT102B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032538']['id'], subject_lookup[('BSIT', 'IT103B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032538']['id'], subject_lookup[('BSIT', 'IT104B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Jayson C. Tatum
if '25260032539' in student_dict:
    enrollments.extend([
        (student_dict['25260032539']['id'], subject_lookup[('BSIT', 'IT101B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032539']['id'], subject_lookup[('BSIT', 'IT102B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032539']['id'], subject_lookup[('BSIT', 'IT103B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032539']['id'], subject_lookup[('BSIT', 'IT104B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Devin A. Booker
if '25260032540' in student_dict:
    enrollments.extend([
        (student_dict['25260032540']['id'], subject_lookup[('BSIT', 'IT101B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032540']['id'], subject_lookup[('BSIT', 'IT102B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032540']['id'], subject_lookup[('BSIT', 'IT103B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032540']['id'], subject_lookup[('BSIT', 'IT104B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Anthony M. Davis
if '25260032541' in student_dict:
    enrollments.extend([
        (student_dict['25260032541']['id'], subject_lookup[('BSIT', 'IT101B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032541']['id'], subject_lookup[('BSIT', 'IT102B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032541']['id'], subject_lookup[('BSIT', 'IT103B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032541']['id'], subject_lookup[('BSIT', 'IT104B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 2 - SECTION A ENROLLMENTS ==========
# Kawhi A. Leonard
if '25260032542' in student_dict:
    enrollments.extend([
        (student_dict['25260032542']['id'], subject_lookup[('BSIT', 'IT201', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032542']['id'], subject_lookup[('BSIT', 'IT202', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032542']['id'], subject_lookup[('BSIT', 'IT203', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032542']['id'], subject_lookup[('BSIT', 'IT204', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Jimmy B. Butler
if '25260032543' in student_dict:
    enrollments.extend([
        (student_dict['25260032543']['id'], subject_lookup[('BSIT', 'IT201', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032543']['id'], subject_lookup[('BSIT', 'IT202', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032543']['id'], subject_lookup[('BSIT', 'IT203', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032543']['id'], subject_lookup[('BSIT', 'IT204', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Damian L. Lillard
if '25260032544' in student_dict:
    enrollments.extend([
        (student_dict['25260032544']['id'], subject_lookup[('BSIT', 'IT201', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032544']['id'], subject_lookup[('BSIT', 'IT202', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032544']['id'], subject_lookup[('BSIT', 'IT203', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032544']['id'], subject_lookup[('BSIT', 'IT204', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Kyrie A. Irving
if '25260032545' in student_dict:
    enrollments.extend([
        (student_dict['25260032545']['id'], subject_lookup[('BSIT', 'IT201', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032545']['id'], subject_lookup[('BSIT', 'IT202', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032545']['id'], subject_lookup[('BSIT', 'IT203', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032545']['id'], subject_lookup[('BSIT', 'IT204', 'A')], None, '1st Semester', '2025-2026'),
    ])

# James E. Harden
if '25260032546' in student_dict:
    enrollments.extend([
        (student_dict['25260032546']['id'], subject_lookup[('BSIT', 'IT201', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032546']['id'], subject_lookup[('BSIT', 'IT202', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032546']['id'], subject_lookup[('BSIT', 'IT203', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032546']['id'], subject_lookup[('BSIT', 'IT204', 'A')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 2 - SECTION B ENROLLMENTS ==========
# Russell W. Westbrook
if '25260032547' in student_dict:
    enrollments.extend([
        (student_dict['25260032547']['id'], subject_lookup[('BSIT', 'IT201B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032547']['id'], subject_lookup[('BSIT', 'IT202B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032547']['id'], subject_lookup[('BSIT', 'IT203B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032547']['id'], subject_lookup[('BSIT', 'IT204B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Chris E. Paul
if '25260032548' in student_dict:
    enrollments.extend([
        (student_dict['25260032548']['id'], subject_lookup[('BSIT', 'IT201B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032548']['id'], subject_lookup[('BSIT', 'IT202B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032548']['id'], subject_lookup[('BSIT', 'IT203B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032548']['id'], subject_lookup[('BSIT', 'IT204B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Zion L. Williamson
if '25260032549' in student_dict:
    enrollments.extend([
        (student_dict['25260032549']['id'], subject_lookup[('BSIT', 'IT201B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032549']['id'], subject_lookup[('BSIT', 'IT202B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032549']['id'], subject_lookup[('BSIT', 'IT203B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032549']['id'], subject_lookup[('BSIT', 'IT204B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Ja T. Morant
if '25260032550' in student_dict:
    enrollments.extend([
        (student_dict['25260032550']['id'], subject_lookup[('BSIT', 'IT201B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032550']['id'], subject_lookup[('BSIT', 'IT202B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032550']['id'], subject_lookup[('BSIT', 'IT203B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032550']['id'], subject_lookup[('BSIT', 'IT204B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Trae N. Young
if '25260032551' in student_dict:
    enrollments.extend([
        (student_dict['25260032551']['id'], subject_lookup[('BSIT', 'IT201B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032551']['id'], subject_lookup[('BSIT', 'IT202B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032551']['id'], subject_lookup[('BSIT', 'IT203B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032551']['id'], subject_lookup[('BSIT', 'IT204B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 3 - SECTION A ENROLLMENTS ==========
# Michael J. Jordan
if '25260032552' in student_dict:
    enrollments.extend([
        (student_dict['25260032552']['id'], subject_lookup[('BSIT', 'IT301', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032552']['id'], subject_lookup[('BSIT', 'IT302', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032552']['id'], subject_lookup[('BSIT', 'IT303', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032552']['id'], subject_lookup[('BSIT', 'IT304', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Kobe B. Bryant
if '25260032553' in student_dict:
    enrollments.extend([
        (student_dict['25260032553']['id'], subject_lookup[('BSIT', 'IT301', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032553']['id'], subject_lookup[('BSIT', 'IT302', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032553']['id'], subject_lookup[('BSIT', 'IT303', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032553']['id'], subject_lookup[('BSIT', 'IT304', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Magic E. Johnson
if '25260032554' in student_dict:
    enrollments.extend([
        (student_dict['25260032554']['id'], subject_lookup[('BSIT', 'IT301', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032554']['id'], subject_lookup[('BSIT', 'IT302', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032554']['id'], subject_lookup[('BSIT', 'IT303', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032554']['id'], subject_lookup[('BSIT', 'IT304', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Larry J. Bird
if '25260032555' in student_dict:
    enrollments.extend([
        (student_dict['25260032555']['id'], subject_lookup[('BSIT', 'IT301', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032555']['id'], subject_lookup[('BSIT', 'IT302', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032555']['id'], subject_lookup[('BSIT', 'IT303', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032555']['id'], subject_lookup[('BSIT', 'IT304', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Shaquille R. ONeal
if '25260032556' in student_dict:
    enrollments.extend([
        (student_dict['25260032556']['id'], subject_lookup[('BSIT', 'IT301', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032556']['id'], subject_lookup[('BSIT', 'IT302', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032556']['id'], subject_lookup[('BSIT', 'IT303', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032556']['id'], subject_lookup[('BSIT', 'IT304', 'A')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 3 - SECTION B ENROLLMENTS ==========
# Tim T. Duncan
if '25260032557' in student_dict:
    enrollments.extend([
        (student_dict['25260032557']['id'], subject_lookup[('BSIT', 'IT301B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032557']['id'], subject_lookup[('BSIT', 'IT302B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032557']['id'], subject_lookup[('BSIT', 'IT303B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032557']['id'], subject_lookup[('BSIT', 'IT304B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Hakeem A. Olajuwon
if '25260032558' in student_dict:
    enrollments.extend([
        (student_dict['25260032558']['id'], subject_lookup[('BSIT', 'IT301B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032558']['id'], subject_lookup[('BSIT', 'IT302B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032558']['id'], subject_lookup[('BSIT', 'IT303B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032558']['id'], subject_lookup[('BSIT', 'IT304B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Dirk W. Nowitzki
if '25260032559' in student_dict:
    enrollments.extend([
        (student_dict['25260032559']['id'], subject_lookup[('BSIT', 'IT301B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032559']['id'], subject_lookup[('BSIT', 'IT302B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032559']['id'], subject_lookup[('BSIT', 'IT303B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032559']['id'], subject_lookup[('BSIT', 'IT304B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Charles W. Barkley
if '25260032560' in student_dict:
    enrollments.extend([
        (student_dict['25260032560']['id'], subject_lookup[('BSIT', 'IT301B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032560']['id'], subject_lookup[('BSIT', 'IT302B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032560']['id'], subject_lookup[('BSIT', 'IT303B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032560']['id'], subject_lookup[('BSIT', 'IT304B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Scottie M. Pippen
if '25260032561' in student_dict:
    enrollments.extend([
        (student_dict['25260032561']['id'], subject_lookup[('BSIT', 'IT301B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032561']['id'], subject_lookup[('BSIT', 'IT302B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032561']['id'], subject_lookup[('BSIT', 'IT303B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032561']['id'], subject_lookup[('BSIT', 'IT304B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 4 - SECTION A ENROLLMENTS ==========
# John H. Stockton
if '25260032562' in student_dict:
    enrollments.extend([
        (student_dict['25260032562']['id'], subject_lookup[('BSIT', 'IT401', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032562']['id'], subject_lookup[('BSIT', 'IT402', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032562']['id'], subject_lookup[('BSIT', 'IT403', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032562']['id'], subject_lookup[('BSIT', 'IT404', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Karl A. Malone
if '25260032563' in student_dict:
    enrollments.extend([
        (student_dict['25260032563']['id'], subject_lookup[('BSIT', 'IT401', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032563']['id'], subject_lookup[('BSIT', 'IT402', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032563']['id'], subject_lookup[('BSIT', 'IT403', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032563']['id'], subject_lookup[('BSIT', 'IT404', 'A')], None, '1st Semester', '2025-2026'),
    ])

# David M. Robinson
if '25260032564' in student_dict:
    enrollments.extend([
        (student_dict['25260032564']['id'], subject_lookup[('BSIT', 'IT401', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032564']['id'], subject_lookup[('BSIT', 'IT402', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032564']['id'], subject_lookup[('BSIT', 'IT403', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032564']['id'], subject_lookup[('BSIT', 'IT404', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Isiah L. Thomas
if '25260032565' in student_dict:
    enrollments.extend([
        (student_dict['25260032565']['id'], subject_lookup[('BSIT', 'IT401', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032565']['id'], subject_lookup[('BSIT', 'IT402', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032565']['id'], subject_lookup[('BSIT', 'IT403', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032565']['id'], subject_lookup[('BSIT', 'IT404', 'A')], None, '1st Semester', '2025-2026'),
    ])

# Patrick A. Ewing
if '25260032566' in student_dict:
    enrollments.extend([
        (student_dict['25260032566']['id'], subject_lookup[('BSIT', 'IT401', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032566']['id'], subject_lookup[('BSIT', 'IT402', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032566']['id'], subject_lookup[('BSIT', 'IT403', 'A')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032566']['id'], subject_lookup[('BSIT', 'IT404', 'A')], None, '1st Semester', '2025-2026'),
    ])

# ========== YEAR 4 - SECTION B ENROLLMENTS ==========
# Kevin M. Garnett
if '25260032567' in student_dict:
    enrollments.extend([
        (student_dict['25260032567']['id'], subject_lookup[('BSIT', 'IT401B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032567']['id'], subject_lookup[('BSIT', 'IT402B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032567']['id'], subject_lookup[('BSIT', 'IT403B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032567']['id'], subject_lookup[('BSIT', 'IT404B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Allen E. Iverson
if '25260032568' in student_dict:
    enrollments.extend([
        (student_dict['25260032568']['id'], subject_lookup[('BSIT', 'IT401B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032568']['id'], subject_lookup[('BSIT', 'IT402B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032568']['id'], subject_lookup[('BSIT', 'IT403B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032568']['id'], subject_lookup[('BSIT', 'IT404B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Steve J. Nash
if '25260032569' in student_dict:
    enrollments.extend([
        (student_dict['25260032569']['id'], subject_lookup[('BSIT', 'IT401B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032569']['id'], subject_lookup[('BSIT', 'IT402B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032569']['id'], subject_lookup[('BSIT', 'IT403B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032569']['id'], subject_lookup[('BSIT', 'IT404B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Jason F. Kidd
if '25260032570' in student_dict:
    enrollments.extend([
        (student_dict['25260032570']['id'], subject_lookup[('BSIT', 'IT401B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032570']['id'], subject_lookup[('BSIT', 'IT402B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032570']['id'], subject_lookup[('BSIT', 'IT403B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032570']['id'], subject_lookup[('BSIT', 'IT404B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Ray A. Allen
if '25260032571' in student_dict:
    enrollments.extend([
        (student_dict['25260032571']['id'], subject_lookup[('BSIT', 'IT401B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032571']['id'], subject_lookup[('BSIT', 'IT402B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032571']['id'], subject_lookup[('BSIT', 'IT403B', 'B')], None, '1st Semester', '2025-2026'),
        (student_dict['25260032571']['id'], subject_lookup[('BSIT', 'IT404B', 'B')], None, '1st Semester', '2025-2026'),
    ])

# Insert enrollments
if enrollments: 
    cursor.executemany('''
        INSERT OR IGNORE INTO enrollments (student_id, subject_id, grade, semester, school_year) 
        VALUES (?, ?, ?, ?, ?)
    ''', enrollments)
    print(f"✅ Enrollments inserted ({len(enrollments)} enrollments)")

conn.commit() 
print("\n" + "="*50)
print("🎉 Database setup complete!")
print("="*50)
print("\n📊 Database Statistics:")
print(f"  • BSIT Students: {len(students_bsit)} (2 sections per year, 5 students per section)")
print(f"  • Employees: {len(employees)}")
print(f"  • Subjects: {len(subjects)}")
print(f"  • Enrollments: {len(enrollments)}")
print("\n👔 EMPLOYEES:")
print("  • Email: ruth.gomez@aclc.edu.ph | Password: ruthgomez123 (Faculty)")
print("  • Email: johncarlo@aclc.edu.ph | Password: johncarlo456 (Staff)")
print("  • Email: gretchy.kim@aclc.edu.ph | Password: gretchy789 (Administrator)") 
print("\n📚 BSIT STUDENTS - All Student Credentials (USN/Password):")

# Year 1 - Section A
print("  Year 1 - Section A:")
print("    • USN: 25260032532 | Password: james123 | Name: LeBron R. James")
print("    • USN: 25260032533 | Password: curry456 | Name: Stephen W. Curry")
print("    • USN: 25260032534 | Password: durant789 | Name: Kevin W. Durant")
print("    • USN: 25260032535 | Password: antetokounmpo123 | Name: Giannis S. Antetokounmpo")
print("    • USN: 25260032536 | Password: doncic456 | Name: Luka M. Doncic")

# Year 1 - Section B
print("  Year 1 - Section B:")
print("    • USN: 25260032537 | Password: jokic789 | Name: Nikola J. Jokic")
print("    • USN: 25260032538 | Password: embiid123 | Name: Joel H. Embiid")
print("    • USN: 25260032539 | Password: tatum456 | Name: Jayson C. Tatum")
print("    • USN: 25260032540 | Password: booker789 | Name: Devin A. Booker")
print("    • USN: 25260032541 | Password: davis123 | Name: Anthony M. Davis")

# Year 2 - Section A
print("  Year 2 - Section A:")
print("    • USN: 25260032542 | Password: leonard456 | Name: Kawhi A. Leonard")
print("    • USN: 25260032543 | Password: butler789 | Name: Jimmy B. Butler")
print("    • USN: 25260032544 | Password: lillard123 | Name: Damian L. Lillard")
print("    • USN: 25260032545 | Password: irving456 | Name: Kyrie A. Irving")
print("    • USN: 25260032546 | Password: harden789 | Name: James E. Harden")

# Year 2 - Section B
print("  Year 2 - Section B:")
print("    • USN: 25260032547 | Password: westbrook123 | Name: Russell W. Westbrook")
print("    • USN: 25260032548 | Password: paul456 | Name: Chris E. Paul")
print("    • USN: 25260032549 | Password: williamson789 | Name: Zion L. Williamson")
print("    • USN: 25260032550 | Password: morant123 | Name: Ja T. Morant")
print("    • USN: 25260032551 | Password: young456 | Name: Trae N. Young")

# Year 3 - Section A
print("  Year 3 - Section A:")
print("    • USN: 25260032552 | Password: jordan789 | Name: Michael J. Jordan")
print("    • USN: 25260032553 | Password: bryant123 | Name: Kobe B. Bryant")
print("    • USN: 25260032554 | Password: johnson456 | Name: Magic E. Johnson")
print("    • USN: 25260032555 | Password: bird789 | Name: Larry J. Bird")
print("    • USN: 25260032556 | Password: oneal123 | Name: Shaquille R. ONeal")

# Year 3 - Section B
print("  Year 3 - Section B:")
print("    • USN: 25260032557 | Password: duncan456 | Name: Tim T. Duncan")
print("    • USN: 25260032558 | Password: olajuwon789 | Name: Hakeem A. Olajuwon")
print("    • USN: 25260032559 | Password: nowitzki123 | Name: Dirk W. Nowitzki")
print("    • USN: 25260032560 | Password: barkley456 | Name: Charles W. Barkley")
print("    • USN: 25260032561 | Password: pippen789 | Name: Scottie M. Pippen")

# Year 4 - Section A
print("  Year 4 - Section A:")
print("    • USN: 25260032562 | Password: stockton123 | Name: John H. Stockton")
print("    • USN: 25260032563 | Password: malone456 | Name: Karl A. Malone")
print("    • USN: 25260032564 | Password: robinson789 | Name: David M. Robinson")
print("    • USN: 25260032565 | Password: thomas123 | Name: Isiah L. Thomas")
print("    • USN: 25260032566 | Password: ewing456 | Name: Patrick A. Ewing")

# Year 4 - Section B
print("  Year 4 - Section B:")
print("    • USN: 25260032567 | Password: garnett789 | Name: Kevin M. Garnett")
print("    • USN: 25260032568 | Password: iverson123 | Name: Allen E. Iverson")
print("    • USN: 25260032569 | Password: nash456 | Name: Steve J. Nash")
print("    • USN: 25260032570 | Password: kidd789 | Name: Jason F. Kidd")
print("    • USN: 25260032571 | Password: allen123 | Name: Ray A. Allen")

print("\n✅ Database file created: portal.db")
print("="*50)
   
conn.close()