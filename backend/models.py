from utils.db import db

class Faculty(db.Model):
    __tablename__ = "faculties"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    subjects = db.Column(db.String(200))  # e.g., "Math,Physics"

class Subject(db.Model):
    __tablename__ = "subjects"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    classes_per_week = db.Column(db.Integer, nullable=False)

class Room(db.Model):
    __tablename__ = "rooms"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)

class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True)
    registration_no = db.Column(db.String(40), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    program = db.Column(db.String(10), default='UG')  # UG or PG
    password = db.Column(db.String(255), nullable=False)  # In production, store hashed password

class Program(db.Model):
    __tablename__ = "programs"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(255))

class Branch(db.Model):
    __tablename__ = "branches"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    program_id = db.Column(db.Integer, db.ForeignKey('programs.id'))
    description = db.Column(db.String(255))
    program = db.relationship("Program")

class Semester(db.Model):
    __tablename__ = "semesters"
    id = db.Column(db.Integer, primary_key=True)
    program_id = db.Column(db.Integer, db.ForeignKey('programs.id'))
    number = db.Column(db.Integer, nullable=False)
    program = db.relationship("Program")

class Course(db.Model):
    __tablename__ = "courses"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    credits = db.Column(db.Integer, nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'))
    subject = db.relationship("Subject")

class CourseOffering(db.Model):
    __tablename__ = "course_offerings"
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    semester_id = db.Column(db.Integer, db.ForeignKey('semesters.id'))
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculties.id'))
    max_students = db.Column(db.Integer, default=60)
    course = db.relationship("Course")
    semester = db.relationship("Semester")
    faculty = db.relationship("Faculty")

class Enrollment(db.Model):
    __tablename__ = "enrollments"
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'))
    course_offering_id = db.Column(db.Integer, db.ForeignKey('course_offerings.id'))
    enrollment_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    student = db.relationship("Student")
    course_offering = db.relationship("CourseOffering")

class Timetable(db.Model):
    __tablename__ = "timetable"
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(20))
    time_slot = db.Column(db.String(20))
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'))
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculties.id'))
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'))
    course_offering_id = db.Column(db.Integer, db.ForeignKey('course_offerings.id'))

    subject = db.relationship("Subject")
    faculty = db.relationship("Faculty")
    room = db.relationship("Room")
    course_offering = db.relationship("CourseOffering")
