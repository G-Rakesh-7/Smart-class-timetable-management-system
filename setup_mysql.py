#!/usr/bin/env python3
"""
MySQL Database Setup Script for Smart Classroom Scheduler
This script will create the database, tables, and populate with sample data.
"""

import pymysql
import os
from datetime import datetime

def get_mysql_connection():
    """Get MySQL connection with fallback credentials"""
    # Try different common MySQL configurations
    configs = [
        {
            'host': 'localhost',
            'user': 'root',
            'password': '',  # No password
            'database': 'timetable_db'
        },
        {
            'host': 'localhost',
            'user': 'root',
            'password': 'root',  # Common password
            'database': 'timetable_db'
        },
        {
            'host': 'localhost',
            'user': 'root',
            'password': 'password',  # Another common password
            'database': 'timetable_db'
        },
        {
            'host': 'localhost',
            'user': 'root',
            'password': '123456',  # Another common password
            'database': 'timetable_db'
        }
    ]
    
    for config in configs:
        try:
            print(f"Trying MySQL connection with user: {config['user']}, password: {'*' * len(config['password']) if config['password'] else '(empty)'}")
            
            # First connect without database to create it
            connection = pymysql.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                charset='utf8mb4'
            )
            
            with connection.cursor() as cursor:
                cursor.execute("CREATE DATABASE IF NOT EXISTS timetable_db")
                print("✅ Database 'timetable_db' created successfully")
            
            connection.close()
            
            # Now connect with database
            connection = pymysql.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                database=config['database'],
                charset='utf8mb4'
            )
            
            print(f"✅ Successfully connected to MySQL with user: {config['user']}")
            return connection, config
            
        except Exception as e:
            print(f"❌ Failed with user {config['user']}: {str(e)}")
            continue
    
    return None, None

def create_tables(connection):
    """Create all required tables"""
    print("\n📋 Creating database tables...")
    
    tables_sql = [
        # Programs table
        """CREATE TABLE IF NOT EXISTS programs (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            description VARCHAR(255)
        )""",
        
        # Branches table
        """CREATE TABLE IF NOT EXISTS branches (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            program_id INT NOT NULL,
            description VARCHAR(255),
            CONSTRAINT fk_branch_program FOREIGN KEY (program_id) REFERENCES programs(id)
        )""",
        
        # Semesters table
        """CREATE TABLE IF NOT EXISTS semesters (
            id INT PRIMARY KEY AUTO_INCREMENT,
            program_id INT NOT NULL,
            number INT NOT NULL,
            CONSTRAINT fk_sem_program FOREIGN KEY (program_id) REFERENCES programs(id)
        )""",
        
        # Faculties table
        """CREATE TABLE IF NOT EXISTS faculties (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            subjects VARCHAR(200)
        )""",
        
        # Subjects table
        """CREATE TABLE IF NOT EXISTS subjects (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            classes_per_week INT NOT NULL
        )""",
        
        # Rooms table
        """CREATE TABLE IF NOT EXISTS rooms (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            capacity INT NOT NULL
        )""",
        
        # Students table
        """CREATE TABLE IF NOT EXISTS students (
            id INT PRIMARY KEY AUTO_INCREMENT,
            registration_no VARCHAR(40) UNIQUE NOT NULL,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(120),
            phone VARCHAR(20),
            program VARCHAR(10) DEFAULT 'UG',
            password VARCHAR(255) NOT NULL
        )""",
        
        # Courses table
        """CREATE TABLE IF NOT EXISTS courses (
            id INT PRIMARY KEY AUTO_INCREMENT,
            code VARCHAR(20) UNIQUE NOT NULL,
            name VARCHAR(100) NOT NULL,
            credits INT NOT NULL,
            subject_id INT,
            CONSTRAINT fk_course_subject FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )""",
        
        # Course offerings table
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
        
        # Enrollments table
        """CREATE TABLE IF NOT EXISTS enrollments (
            id INT PRIMARY KEY AUTO_INCREMENT,
            student_id INT NOT NULL,
            course_offering_id INT NOT NULL,
            enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            CONSTRAINT fk_enr_student FOREIGN KEY (student_id) REFERENCES students(id),
            CONSTRAINT fk_enr_offering FOREIGN KEY (course_offering_id) REFERENCES course_offerings(id),
            UNIQUE(student_id, course_offering_id)
        )""",
        
        # Timetable table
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
    
    with connection.cursor() as cursor:
        for sql in tables_sql:
            cursor.execute(sql)
        connection.commit()
    
    print("✅ All tables created successfully")

def populate_sample_data(connection):
    """Populate database with sample data"""
    print("\n📊 Populating database with sample data...")
    
    with connection.cursor() as cursor:
        # Insert programs
        cursor.execute("INSERT IGNORE INTO programs (id, name, description) VALUES (1, 'UG', 'Undergraduate Program'), (2, 'PG', 'Postgraduate Program')")
        
        # Insert branches
        cursor.execute("""
            INSERT IGNORE INTO branches (name, program_id, description) VALUES 
            ('CSE', 1, 'Computer Science and Engineering'),
            ('ECE', 1, 'Electronics and Communication Engineering'),
            ('CS', 2, 'Computer Science'),
            ('IT', 2, 'Information Technology')
        """)
        
        # Insert semesters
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
        
        # Insert sample students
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
    
    print("✅ Sample data populated successfully")

def main():
    """Main setup function"""
    print("🚀 Setting up MySQL database for Smart Classroom Scheduler")
    print("=" * 60)
    
    # Get MySQL connection
    connection, config = get_mysql_connection()
    
    if not connection:
        print("\n❌ Could not connect to MySQL. Please check:")
        print("1. MySQL server is running")
        print("2. MySQL credentials are correct")
        print("3. MySQL is installed and accessible")
        return False
    
    try:
        # Create tables
        create_tables(connection)
        
        # Populate sample data
        populate_sample_data(connection)
        
        print(f"\n🎉 MySQL database setup completed successfully!")
        print(f"📋 Database: timetable_db")
        print(f"👤 User: {config['user']}")
        print(f"🔑 Password: {'*' * len(config['password']) if config['password'] else '(empty)'}")
        print(f"🌐 Host: {config['host']}")
        
        # Save connection string for backend
        connection_string = f"mysql+pymysql://{config['user']}:{config['password']}@{config['host']}:3306/timetable_db"
        print(f"\n🔗 Connection string for backend:")
        print(f"DATABASE_URL={connection_string}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error during setup: {str(e)}")
        return False
    
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    success = main()
    if success:
        print("\n✅ Setup completed! You can now run the backend with MySQL.")
    else:
        print("\n❌ Setup failed. Please check MySQL configuration.")
