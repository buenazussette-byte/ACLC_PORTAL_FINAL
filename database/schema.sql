CREATE DATABASE IF NOT EXISTS portal_db;
USE portal_db;

-- Students table
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usn VARCHAR(50) UNIQUE NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    program VARCHAR(50) NOT NULL,
    year_level INT NOT NULL,
    section VARCHAR(10) NOT NULL DEFAULT 'A',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Employees table
CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(100) UNIQUE NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    position VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Subjects table
CREATE TABLE IF NOT EXISTS subjects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_code VARCHAR(20) UNIQUE NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    units INT NOT NULL,
    section VARCHAR(10) NOT NULL
);

-- Enrollments table
CREATE TABLE IF NOT EXISTS enrollments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    grade FLOAT DEFAULT NULL,
    semester VARCHAR(20) NOT NULL,
    school_year VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
    UNIQUE KEY unique_enrollment (student_id, subject_id)
);

-- Insert sample subjects
INSERT INTO subjects (subject_code, subject_name, units, section) VALUES
('IT101', 'Introduction to Computing', 3, 'A'),
('IT102', 'Programming Fundamentals', 3, 'A'),
('IT103', 'Database Management', 3, 'A'),
('IT104', 'Web Development', 3, 'A');

-- Insert sample students (passwords will be hashed in application)
INSERT INTO students (usn, full_name, email, program, year_level, section, password) VALUES
('25260031926', 'Zae R. Garcia', 'zae.@aclc.edu.ph', 'BSIT', 2, 'B', ''),
('25260032127', 'Tom A. Jeon', 'tom.jeon@aclc.edu.ph', 'BSIT', 2, 'B', '');

-- Insert sample employees
INSERT INTO employees (email, full_name, position, password) VALUES
('ruth.gomez@aclc.edu.ph', 'Mary Ruth C. Gomez', 'Faculty', ''),
('johncarlo@aclc.edu.ph', 'John Carlo W. Yolo', 'Teacher', '');  

-- Add subject_program column to subjects table
ALTER TABLE subjects ADD COLUMN subject_program VARCHAR(10);

-- Update subjects with their respective programs
UPDATE subjects SET subject_program = 'BSIT' WHERE subject_code IN ('IT101', 'IT102', 'IT103', 'IT104');
UPDATE subjects SET subject_program = 'BSCS' WHERE subject_code IN ('CS101', 'CS102', 'CS103', 'CS104');
UPDATE subjects SET subject_program = 'BSBA' WHERE subject_code IN ('BA101', 'BA102', 'BA103', 'BA104');
UPDATE subjects SET subject_program = 'BSHM' WHERE subject_code IN ('HM101', 'HM102', 'HM103', 'HM104');
UPDATE subjects SET subject_program = 'BSA' WHERE subject_code IN ('AC101', 'AC102', 'AC103', 'AC104'); 

-- Recreate subjects table with program association
DROP TABLE IF EXISTS subjects;
CREATE TABLE subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_code VARCHAR(20) UNIQUE NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    units INTEGER NOT NULL,
    section VARCHAR(10) NOT NULL,
    subject_program VARCHAR(10) NOT NULL
);

-- Insert subjects for each program
-- BSIT Subjects
INSERT INTO subjects (subject_code, subject_name, units, section, subject_program) VALUES
('IT101', 'Introduction to Computing', 3, 'A', 'BSIT'),
('IT102', 'Programming Fundamentals', 3, 'A', 'BSIT'),
('IT103', 'Database Management', 3, 'A', 'BSIT'),
('IT104', 'Web Development', 3, 'A', 'BSIT'),
('IT105', 'Networking', 3, 'A', 'BSIT');

-- BSCS Subjects
INSERT INTO subjects (subject_code, subject_name, units, section, subject_program) VALUES
('CS101', 'Data Structures', 3, 'A', 'BSCS'),
('CS102', 'Algorithms', 3, 'A', 'BSCS'),
('CS103', 'Operating Systems', 3, 'A', 'BSCS'),
('CS104', 'Computer Architecture', 3, 'A', 'BSCS'); 

-- BSBA Subjects
INSERT INTO subjects (subject_code, subject_name, units, section, subject_program) VALUES
('BA101', 'Business Management', 3, 'A', 'BSBA'),
('BA102', 'Marketing Principles', 3, 'A', 'BSBA'),
('BA103', 'Financial Accounting', 3, 'A', 'BSBA'),
('BA104', 'Business Ethics', 3, 'A', 'BSBA');

-- BSHM Subjects
INSERT INTO subjects (subject_code, subject_name, units, section, subject_program) VALUES
('HM101', 'Hospitality Management', 3, 'A', 'BSHM'),
('HM102', 'Food and Beverage', 3, 'A', 'BSHM'),
('HM103', 'Hotel Operations', 3, 'A', 'BSHM'),
('HM104', 'Tourism Management', 3, 'A', 'BSHM');

-- BSA Subjects
INSERT INTO subjects (subject_code, subject_name, units, section, subject_program) VALUES
('AC101', 'Fundamentals of Accounting', 3, 'A', 'BSA'),
('AC102', 'Financial Accounting', 3, 'A', 'BSA'),
('AC103', 'Managerial Accounting', 3, 'A', 'BSA'),
('AC104', 'Taxation', 3, 'A', 'BSA');