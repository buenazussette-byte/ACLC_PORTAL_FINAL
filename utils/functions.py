import MySQLdb.cursors

class DatabaseHelper:
    def __init__(self, mysql):
        self.mysql = mysql
    
    def get_student_grades(self, student_id):
        cursor = self.mysql.cursor()
        cursor.execute("""
            SELECT s.subject_code, s.subject_name, s.units, s.section, e.grade 
            FROM enrollments e
            JOIN subjects s ON e.subject_id = s.id
            WHERE e.student_id = %s
            ORDER BY s.subject_code
        """, (student_id,))
        return cursor.fetchall()
    
    def calculate_gpa(self, grades):
        total_points = 0
        total_units = 0
        for grade in grades:
            if grade['grade']:
                total_points += grade['grade'] * grade['units']
                total_units += grade['units']
        return round(total_points / total_units, 2) if total_units > 0 else 0 