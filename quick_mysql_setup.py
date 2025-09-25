#!/usr/bin/env python3
"""
Quick MySQL Setup for Smart Classroom Scheduler
This script will try to connect to MySQL and set up the database.
"""

import pymysql
import os
import sys

def try_mysql_connection():
    """Try to connect to MySQL with different configurations"""
    print("🔍 Trying to connect to MySQL...")
    
    # Common MySQL configurations to try
    configs = [
        {'host': 'localhost', 'user': 'root', 'password': '', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': 'root', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': 'password', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': '123456', 'port': 3306},
        {'host': '127.0.0.1', 'user': 'root', 'password': '', 'port': 3306},
    ]
    
    for i, config in enumerate(configs, 1):
        try:
            print(f"  {i}. Trying {config['user']}@{config['host']}:{config['port']} (password: {'*' * len(config['password']) if config['password'] else '(empty)'})")
            
            connection = pymysql.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                port=config['port'],
                charset='utf8mb4',
                connect_timeout=5
            )
            
            print(f"     ✅ SUCCESS! Connected to MySQL")
            return connection, config
            
        except Exception as e:
            print(f"     ❌ Failed: {str(e)[:60]}...")
    
    return None, None

def setup_database(connection, config):
    """Set up the database and tables"""
    print("\n📋 Setting up database and tables...")
    
    try:
        with connection.cursor() as cursor:
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS timetable_db")
            print("✅ Database 'timetable_db' created")
            
            # Use the database
            cursor.execute("USE timetable_db")
            
            # Create tables
            tables = [
                """CREATE TABLE IF NOT EXISTS programs (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50) NOT NULL,
                    description VARCHAR(255)
                )""",
                
                """CREATE TABLE IF NOT EXISTS branches (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50) NOT NULL,
                    program_id INT NOT NULL,
                    description VARCHAR(255),
                    CONSTRAINT fk_branch_program FOREIGN KEY (program_id) REFERENCES programs(id)
                )""",
                
                """CREATE TABLE IF NOT EXISTS semesters (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    program_id INT NOT NULL,
                    number INT NOT NULL,
                    CONSTRAINT fk_sem_program FOREIGN KEY (program_id) REFERENCES programs(id)
                )""",
                
                """CREATE TABLE IF NOT EXISTS faculties (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50) NOT NULL,
                    subjects VARCHAR(200)
                )""",
                
                """CREATE TABLE IF NOT EXISTS subjects (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50) NOT NULL,
                    classes_per_week INT NOT NULL
                )""",
                
                """CREATE TABLE IF NOT EXISTS rooms (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50) NOT NULL,
                    capacity INT NOT NULL
                )""",
                
                """CREATE TABLE IF NOT EXISTS students (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    registration_no VARCHAR(40) UNIQUE NOT NULL,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(120),
                    phone VARCHAR(20),
                    program VARCHAR(10) DEFAULT 'UG',
                    password VARCHAR(255) NOT NULL
                )""",
                
                """CREATE TABLE IF NOT EXISTS courses (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    code VARCHAR(20) UNIQUE NOT NULL,
                    name VARCHAR(100) NOT NULL,
                    credits INT NOT NULL,
                    subject_id INT,
                    CONSTRAINT fk_course_subject FOREIGN KEY (subject_id) REFERENCES subjects(id)
                )""",
                
                """CREATE TABLE IF NOT EXISTS course_offerings (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    course_id INT NOT NULL,
                    semester_id INT NOT NULL,
                    faculty_id INT,
                    max_students INT DEFAULT 60,
                    CONSTRAINT fk_off_course FOREIGN KEY (course_id) REFERENCES courses(id),
                    CONSTRAINT fk_off_sem FOREIGN KEY (semester_id) REFERENCES semesters(id),
                    CONSTRAINT fk_off_fac FOREIGN KEY (faculty_id) REFERENCES faculties(id)
                )""",
                
                """CREATE TABLE IF NOT EXISTS enrollments (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    student_id INT NOT NULL,
                    course_offering_id INT NOT NULL,
                    enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    CONSTRAINT fk_enr_student FOREIGN KEY (student_id) REFERENCES students(id),
                    CONSTRAINT fk_enr_offering FOREIGN KEY (course_offering_id) REFERENCES course_offerings(id),
                    UNIQUE(student_id, course_offering_id)
                )""",
                
                """CREATE TABLE IF NOT EXISTS timetable (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    day VARCHAR(20),
                    time_slot VARCHAR(20),
                    subject_id INT,
                    faculty_id INT,
                    room_id INT,
                    course_offering_id INT,
                    CONSTRAINT fk_tt_subject FOREIGN KEY (subject_id) REFERENCES subjects(id),
                    CONSTRAINT fk_tt_faculty FOREIGN KEY (faculty_id) REFERENCES faculties(id),
                    CONSTRAINT fk_tt_room FOREIGN KEY (room_id) REFERENCES rooms(id),
                    CONSTRAINT fk_tt_offering FOREIGN KEY (course_offering_id) REFERENCES course_offerings(id)
                )"""
            ]
            
            for table_sql in tables:
                cursor.execute(table_sql)
            
            # Insert sample data
            cursor.execute("INSERT IGNORE INTO programs (id, name, description) VALUES (1, 'UG', 'Undergraduate Program'), (2, 'PG', 'Postgraduate Program')")
            cursor.execute("""
                INSERT IGNORE INTO branches (name, program_id, description) VALUES 
                ('CSE', 1, 'Computer Science and Engineering'),
                ('ECE', 1, 'Electronics and Communication Engineering'),
                ('CS', 2, 'Computer Science'),
                ('IT', 2, 'Information Technology')
            """)
            cursor.execute("""
                INSERT IGNORE INTO semesters (program_id, number) VALUES 
                (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8),
                (2, 1), (2, 2), (2, 3), (2, 4)
            """)
            
            # Insert sample faculties
            faculty_names = [
                "Prof. Thomas Davis", "Dr. Sarah Johnson", "Prof. Michael Chen", 
                "Dr. Emily Rodriguez", "Prof. James Wilson", "Dr. Lisa Wang", 
                "Prof. Robert Brown", "Dr. Maria Garcia", "Prof. David Kim", "Dr. Jennifer Lee"
            ]
            for name in faculty_names:
                cursor.execute("INSERT IGNORE INTO faculties (name, subjects) VALUES (%s, %s)", (name, ""))
            
            # Insert sample rooms
            for i in range(1, 21):
                cursor.execute("INSERT IGNORE INTO rooms (name, capacity) VALUES (%s, %s)", (f"Room {i}", 60))
            
            # Insert sample students including harsha
            sample_students = [
                ("harsha", "Harsha", "harsha@example.com", "+91 98765 43210", "UG", "password123"),
                ("prajwal", "Prajwal", "prajwal@example.com", "+91 98765 43211", "UG", "password123"),
                ("admin", "Admin User", "admin@example.com", "+91 00000 00000", "UG", "admin"),
                ("22CS1001", "Test User", "test@example.com", "+91 98765 43212", "UG", "password123")
            ]
            
            for reg_no, name, email, phone, program, password in sample_students:
                cursor.execute("""
                    INSERT IGNORE INTO students (registration_no, name, email, phone, program, password) 
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (reg_no, name, email, phone, program, password))
            
            connection.commit()
            print("✅ All tables created and sample data inserted")
        
        return True
        
    except Exception as e:
        print(f"❌ Error setting up database: {e}")
        return False

def main():
    """Main function"""
    print("🚀 Quick MySQL Setup for Smart Classroom Scheduler")
    print("=" * 60)
    
    # Try to connect to MySQL
    connection, config = try_mysql_connection()
    
    if not connection:
        print("\n❌ Could not connect to MySQL. Please check:")
        print("1. MySQL server is running")
        print("2. MySQL is installed")
        print("3. MySQL credentials are correct")
        print("\n💡 Alternative: The backend is already working with SQLite!")
        print("   You can continue using the current setup.")
        return False
    
    try:
        # Set up database
        if setup_database(connection, config):
            print(f"\n🎉 MySQL setup completed successfully!")
            
            # Generate connection string
            connection_string = f"mysql+pymysql://{config['user']}:{config['password']}@{config['host']}:{config['port']}/timetable_db"
            print(f"\n🔗 MySQL Connection String:")
            print(f"DATABASE_URL={connection_string}")
            
            # Save to .env file
            with open('.env', 'w') as f:
                f.write(f"DATABASE_URL={connection_string}\n")
            print(f"\n💾 Connection string saved to .env file")
            
            print(f"\n✅ You can now run the backend with MySQL!")
            print(f"   python backend/app.py")
            
            return True
        else:
            print(f"\n❌ Failed to set up database")
            return False
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False
    
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n💡 The backend is already working with SQLite!")
        print("   You can continue using the current setup or install MySQL.")
