-- Advanced timetable schema for course offerings and enrollments
-- Run this in MySQL Workbench after creating timetable_db

-- First, create basic tables that don't have foreign key dependencies
-- Programs table
CREATE TABLE IF NOT EXISTS programs (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  description VARCHAR(255)
);

-- Branches table
CREATE TABLE IF NOT EXISTS branches (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  program_id INT NOT NULL,
  description VARCHAR(255),
  CONSTRAINT fk_branch_program FOREIGN KEY (program_id) REFERENCES programs(id)
);

-- Semesters table
CREATE TABLE IF NOT EXISTS semesters (
  id INT PRIMARY KEY AUTO_INCREMENT,
  program_id INT NOT NULL,
  number INT NOT NULL,
  CONSTRAINT fk_sem_program FOREIGN KEY (program_id) REFERENCES programs(id)
);

-- Courses table (without foreign key to subjects for now)
CREATE TABLE IF NOT EXISTS courses (
  id INT PRIMARY KEY AUTO_INCREMENT,
  code VARCHAR(20) UNIQUE NOT NULL,
  name VARCHAR(100) NOT NULL,
  credits INT NOT NULL
);

-- Create basic tables that other tables depend on
-- Faculties table (needed by course_offerings)
CREATE TABLE IF NOT EXISTS faculties (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  subjects VARCHAR(200)
);

-- Subjects table (needed by courses)
CREATE TABLE IF NOT EXISTS subjects (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  classes_per_week INT NOT NULL
);

-- Rooms table (needed by timetable)
CREATE TABLE IF NOT EXISTS rooms (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  capacity INT NOT NULL
);

-- Students table (needed by enrollments)
CREATE TABLE IF NOT EXISTS students (
  id INT PRIMARY KEY AUTO_INCREMENT,
  registration_no VARCHAR(40) UNIQUE NOT NULL,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(120),
  phone VARCHAR(20),
  program VARCHAR(10) DEFAULT 'UG',
  password VARCHAR(255) NOT NULL
);

-- Course offerings (courses offered in specific semesters)
CREATE TABLE IF NOT EXISTS course_offerings (
  id INT PRIMARY KEY AUTO_INCREMENT,
  course_id INT NOT NULL,
  semester_id INT NOT NULL,
  faculty_id INT,
  max_students INT DEFAULT 60,
  CONSTRAINT fk_off_course FOREIGN KEY (course_id) REFERENCES courses(id),
  CONSTRAINT fk_off_sem FOREIGN KEY (semester_id) REFERENCES semesters(id),
  CONSTRAINT fk_off_fac FOREIGN KEY (faculty_id) REFERENCES faculties(id)
);

-- Student enrollments
CREATE TABLE IF NOT EXISTS enrollments (
  id INT PRIMARY KEY AUTO_INCREMENT,
  student_id INT NOT NULL,
  course_offering_id INT NOT NULL,
  enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_enr_student FOREIGN KEY (student_id) REFERENCES students(id),
  CONSTRAINT fk_enr_offering FOREIGN KEY (course_offering_id) REFERENCES course_offerings(id),
  UNIQUE(student_id, course_offering_id)
);

-- Insert sample data
INSERT INTO programs (name, description) VALUES 
('UG', 'Undergraduate Program'),
('PG', 'Postgraduate Program');

-- Insert branches
INSERT INTO branches (name, program_id, description) VALUES 
('CSE', 1, 'Computer Science and Engineering'),
('ECE', 1, 'Electronics and Communication Engineering'),
('CS', 2, 'Computer Science'),
('IT', 2, 'Information Technology');

-- Insert semesters (8 for UG, 4 for PG)
INSERT INTO semesters (program_id, number) VALUES 
(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8),
(2, 1), (2, 2), (2, 3), (2, 4);

-- Sample courses
INSERT INTO courses (code, name, credits) VALUES 
('CS101', 'Programming Fundamentals', 4),
('CS102', 'Data Structures', 4),
('CS201', 'Algorithms', 4),
('CS301', 'Database Systems', 3),
('CS401', 'Machine Learning', 3);

-- Helpful indices
CREATE INDEX IF NOT EXISTS idx_timetable_day_slot ON timetable(day, time_slot);
CREATE INDEX IF NOT EXISTS idx_room_capacity ON rooms(capacity);
CREATE INDEX IF NOT EXISTS idx_enrollment_student ON enrollments(student_id);
CREATE INDEX IF NOT EXISTS idx_offering_semester ON course_offerings(semester_id);
