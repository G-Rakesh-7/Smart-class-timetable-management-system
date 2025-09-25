#!/usr/bin/env python3
"""
MySQL Connection Finder Script
This script will help find the correct MySQL configuration.
"""

import pymysql
import subprocess
import os
import sys

def check_mysql_service():
    """Check if MySQL service is running"""
    print("🔍 Checking MySQL service status...")
    
    try:
        # Try to find MySQL service
        result = subprocess.run(['sc', 'query', 'mysql'], capture_output=True, text=True, shell=True)
        if 'RUNNING' in result.stdout:
            print("✅ MySQL service is running")
            return True
        else:
            print("❌ MySQL service is not running")
            print("Please start MySQL service or install MySQL")
            return False
    except Exception as e:
        print(f"❌ Could not check MySQL service: {e}")
        return False

def try_mysql_connections():
    """Try various MySQL connection configurations"""
    print("\n🔍 Trying different MySQL connection configurations...")
    
    # Common MySQL configurations
    configs = [
        # No password
        {'host': 'localhost', 'user': 'root', 'password': '', 'port': 3306},
        {'host': '127.0.0.1', 'user': 'root', 'password': '', 'port': 3306},
        
        # Common passwords
        {'host': 'localhost', 'user': 'root', 'password': 'root', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': 'password', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': '123456', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': 'mysql', 'port': 3306},
        {'host': 'localhost', 'user': 'root', 'password': 'admin', 'port': 3306},
        
        # Different ports
        {'host': 'localhost', 'user': 'root', 'password': '', 'port': 3307},
        {'host': 'localhost', 'user': 'root', 'password': 'root', 'port': 3307},
        
        # Different users
        {'host': 'localhost', 'user': 'mysql', 'password': '', 'port': 3306},
        {'host': 'localhost', 'user': 'admin', 'password': 'admin', 'port': 3306},
    ]
    
    successful_configs = []
    
    for i, config in enumerate(configs, 1):
        try:
            print(f"  {i:2d}. Trying {config['user']}@{config['host']}:{config['port']} (password: {'*' * len(config['password']) if config['password'] else '(empty)'})")
            
            connection = pymysql.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                port=config['port'],
                charset='utf8mb4',
                connect_timeout=5
            )
            
            print(f"     ✅ SUCCESS! Connection established")
            successful_configs.append(config)
            connection.close()
            
        except Exception as e:
            print(f"     ❌ Failed: {str(e)[:50]}...")
    
    return successful_configs

def create_database_and_tables(config):
    """Create database and tables with the working configuration"""
    print(f"\n📋 Creating database and tables with working config...")
    
    try:
        # Connect without database first
        connection = pymysql.connect(
            host=config['host'],
            user=config['user'],
            password=config['password'],
            port=config['port'],
            charset='utf8mb4'
        )
        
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
        
        connection.close()
        return True
        
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        return False

def main():
    """Main function"""
    print("🔍 MySQL Connection Finder for Smart Classroom Scheduler")
    print("=" * 60)
    
    # Check if MySQL service is running
    if not check_mysql_service():
        print("\n💡 To start MySQL service:")
        print("1. Open Services (services.msc)")
        print("2. Find 'MySQL' service")
        print("3. Right-click and select 'Start'")
        print("\nOr install MySQL if not installed:")
        print("https://dev.mysql.com/downloads/installer/")
        return False
    
    # Try different connection configurations
    successful_configs = try_mysql_connections()
    
    if not successful_configs:
        print("\n❌ No working MySQL configurations found.")
        print("\n💡 Possible solutions:")
        print("1. Check if MySQL is installed and running")
        print("2. Reset MySQL root password")
        print("3. Check MySQL port (default 3306)")
        print("4. Check firewall settings")
        return False
    
    # Use the first successful configuration
    config = successful_configs[0]
    print(f"\n🎉 Found working MySQL configuration!")
    print(f"   Host: {config['host']}")
    print(f"   Port: {config['port']}")
    print(f"   User: {config['user']}")
    print(f"   Password: {'*' * len(config['password']) if config['password'] else '(empty)'}")
    
    # Create database and tables
    if create_database_and_tables(config):
        print(f"\n✅ MySQL setup completed successfully!")
        
        # Generate connection string
        connection_string = f"mysql+pymysql://{config['user']}:{config['password']}@{config['host']}:{config['port']}/timetable_db"
        print(f"\n🔗 Use this connection string in your backend:")
        print(f"DATABASE_URL={connection_string}")
        
        # Save to .env file
        with open('.env', 'w') as f:
            f.write(f"DATABASE_URL={connection_string}\n")
        print(f"\n💾 Connection string saved to .env file")
        
        return True
    else:
        print(f"\n❌ Failed to create database and tables")
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🚀 You can now run the backend with MySQL!")
        print("   python backend/app.py")
    else:
        print("\n❌ MySQL setup failed. Please check the configuration.")
