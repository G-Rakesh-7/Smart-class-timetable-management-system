#!/usr/bin/env python3
"""
Script to populate the database with CSE course data
Run this after the database is created to add all CSE courses, faculties, and rooms
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app
from models import *
from cse_courses_data import CSE_COURSES, CSE_FACULTIES, CSE_ROOMS
from utils.db import db

def populate_database():
    """Populate the database with CSE course data"""
    
    with app.app_context():
        print("Starting database population...")
        
        # Clear existing data
        print("Clearing existing data...")
        db.session.query(Enrollment).delete()
        db.session.query(CourseOffering).delete()
        db.session.query(Timetable).delete()
        db.session.query(Course).delete()
        db.session.query(Subject).delete()
        db.session.query(Faculty).delete()
        db.session.query(Room).delete()
        db.session.query(Semester).delete()
        db.session.query(Branch).delete()
        db.session.query(Program).delete()
        db.session.commit()
        
        # Create programs
        print("Creating programs...")
        ug_program = Program(name="UG", description="Undergraduate Program")
        pg_program = Program(name="PG", description="Postgraduate Program")
        db.session.add(ug_program)
        db.session.add(pg_program)
        db.session.commit()
        
        # Create branches
        print("Creating branches...")
        cse_branch = Branch(name="CSE", program_id=ug_program.id, description="Computer Science and Engineering")
        ece_branch = Branch(name="ECE", program_id=ug_program.id, description="Electronics and Communication Engineering")
        cs_branch = Branch(name="CS", program_id=pg_program.id, description="Computer Science")
        it_branch = Branch(name="IT", program_id=pg_program.id, description="Information Technology")
        
        db.session.add(cse_branch)
        db.session.add(ece_branch)
        db.session.add(cs_branch)
        db.session.add(it_branch)
        db.session.commit()
        
        # Create semesters
        print("Creating semesters...")
        # UG semesters (1-8)
        for i in range(1, 9):
            semester = Semester(program_id=ug_program.id, number=i)
            db.session.add(semester)
        
        # PG semesters (1-4)
        for i in range(1, 5):
            semester = Semester(program_id=pg_program.id, number=i)
            db.session.add(semester)
        
        db.session.commit()
        
        # Create faculties
        print("Creating faculties...")
        faculty_objects = []
        for faculty_data in CSE_FACULTIES:
            faculty = Faculty(name=faculty_data["name"], subjects=faculty_data["subjects"])
            db.session.add(faculty)
            faculty_objects.append(faculty)
        db.session.commit()
        
        # Create rooms
        print("Creating rooms...")
        room_objects = []
        for room_data in CSE_ROOMS:
            room = Room(name=room_data["name"], capacity=room_data["capacity"])
            db.session.add(room)
            room_objects.append(room)
        db.session.commit()
        
        # Create subjects
        print("Creating subjects...")
        subject_map = {}
        all_courses = []
        for semester_name, courses in CSE_COURSES.items():
            for course_data in courses:
                if course_data["name"] not in subject_map:
                    subject = Subject(
                        name=course_data["name"],
                        classes_per_week=3 if course_data["type"] in ["T", "TP"] else 2
                    )
                    db.session.add(subject)
                    subject_map[course_data["name"]] = subject
        
        db.session.commit()
        
        # Create courses
        print("Creating courses...")
        course_map = {}
        for semester_name, courses in CSE_COURSES.items():
            for course_data in courses:
                if course_data["code"] not in course_map:
                    subject = subject_map.get(course_data["name"])
                    course = Course(
                        code=course_data["code"],
                        name=course_data["name"],
                        credits=course_data["credits"],
                        subject_id=subject.id if subject else None
                    )
                    db.session.add(course)
                    course_map[course_data["code"]] = course
        
        db.session.commit()
        
        # Create course offerings for CSE
        print("Creating course offerings for CSE...")
        cse_semesters = Semester.query.filter_by(program_id=ug_program.id).all()
        
        for semester in cse_semesters:
            semester_name = f"Semester {semester.number}"
            if semester_name in CSE_COURSES:
                courses = CSE_COURSES[semester_name]
                for course_data in courses:
                    course = course_map.get(course_data["code"])
                    if course:
                        # Assign random faculty
                        import random
                        faculty = random.choice(faculty_objects)
                        
                        offering = CourseOffering(
                            course_id=course.id,
                            semester_id=semester.id,
                            faculty_id=faculty.id,
                            max_students=60
                        )
                        db.session.add(offering)
        
        db.session.commit()
        
        print("Database population completed successfully!")
        print(f"Created {len(faculty_objects)} faculties")
        print(f"Created {len(room_objects)} rooms")
        print(f"Created {len(subject_map)} subjects")
        print(f"Created {len(course_map)} courses")
        
        # Count course offerings
        offering_count = CourseOffering.query.count()
        print(f"Created {offering_count} course offerings")

if __name__ == "__main__":
    populate_database()
