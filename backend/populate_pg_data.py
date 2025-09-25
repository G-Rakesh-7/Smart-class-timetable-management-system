#!/usr/bin/env python3
"""
Populate PG (Postgraduate) Data for Smart Classroom Scheduler
This script adds PG subjects, courses, faculties, rooms, and course offerings
"""

from app import app
from models import Subject, Course, Faculty, Room, CourseOffering, Program, Semester
from utils.db import db
from pg_courses_data import PG_COURSE_DATA, PG_FACULTY_DATA, PG_ROOM_DATA
import random

def populate_pg_data():
    """Populate database with PG data"""
    print("🚀 Starting PG Data Population...")
    
    with app.app_context():
        # Get PG program
        pg_program = Program.query.filter_by(name='PG').first()
        if not pg_program:
            print("❌ PG program not found!")
            return
        
        print(f"✅ Found PG program: {pg_program.name}")
        
        # Get PG semesters
        pg_semesters = Semester.query.filter_by(program_id=pg_program.id).all()
        print(f"✅ Found {len(pg_semesters)} PG semesters")
        
        # 1. Add PG Subjects
        print("\n📚 Adding PG Subjects...")
        pg_subjects = []
        for semester_data in PG_COURSE_DATA.values():
            for course_data in semester_data:
                subject_name = course_data['name']
                # Check if subject already exists
                existing_subject = Subject.query.filter_by(name=subject_name).first()
                if not existing_subject:
                    # Set classes_per_week based on course type
                    classes_per_week = 3 if course_data['category'] == 'Lab' else 4
                    subject = Subject(name=subject_name, classes_per_week=classes_per_week)
                    db.session.add(subject)
                    pg_subjects.append(subject)
                    print(f"  ➕ Added subject: {subject_name} ({classes_per_week} classes/week)")
                else:
                    pg_subjects.append(existing_subject)
        
        db.session.commit()
        print(f"✅ Added {len(pg_subjects)} PG subjects")
        
        # 2. Add PG Courses
        print("\n📖 Adding PG Courses...")
        pg_courses = []
        for semester_data in PG_COURSE_DATA.values():
            for course_data in semester_data:
                # Find corresponding subject
                subject = Subject.query.filter_by(name=course_data['name']).first()
                if subject:
                    # Check if course already exists
                    existing_course = Course.query.filter_by(code=course_data['code']).first()
                    if not existing_course:
                        course = Course(
                            code=course_data['code'],
                            name=course_data['name'],
                            credits=course_data['credits'],
                            subject_id=subject.id
                        )
                        db.session.add(course)
                        pg_courses.append(course)
                        print(f"  ➕ Added course: {course_data['code']} - {course_data['name']}")
                    else:
                        pg_courses.append(existing_course)
        
        db.session.commit()
        print(f"✅ Added {len(pg_courses)} PG courses")
        
        # 3. Add PG Faculty
        print("\n👨‍🏫 Adding PG Faculty...")
        pg_faculties = []
        for faculty_data in PG_FACULTY_DATA:
            # Check if faculty already exists
            existing_faculty = Faculty.query.filter_by(name=faculty_data['name']).first()
            if not existing_faculty:
                faculty = Faculty(
                    name=faculty_data['name'],
                    subjects=faculty_data['department']  # Using department as subjects for now
                )
                db.session.add(faculty)
                pg_faculties.append(faculty)
                print(f"  ➕ Added faculty: {faculty_data['name']}")
            else:
                pg_faculties.append(existing_faculty)
        
        db.session.commit()
        print(f"✅ Added {len(pg_faculties)} PG faculty members")
        
        # 4. Add PG Rooms
        print("\n🏢 Adding PG Rooms...")
        pg_rooms = []
        for room_data in PG_ROOM_DATA:
            # Check if room already exists
            existing_room = Room.query.filter_by(name=room_data['name']).first()
            if not existing_room:
                room = Room(
                    name=room_data['name'],
                    capacity=room_data['capacity']
                )
                db.session.add(room)
                pg_rooms.append(room)
                print(f"  ➕ Added room: {room_data['name']} (Capacity: {room_data['capacity']})")
            else:
                pg_rooms.append(existing_room)
        
        db.session.commit()
        print(f"✅ Added {len(pg_rooms)} PG rooms")
        
        # 5. Add PG Course Offerings
        print("\n📋 Adding PG Course Offerings...")
        course_offerings_added = 0
        
        for semester_num, courses_data in PG_COURSE_DATA.items():
            # Find the semester
            semester = Semester.query.filter_by(program_id=pg_program.id, number=semester_num).first()
            if not semester:
                print(f"  ❌ Semester {semester_num} not found for PG")
                continue
            
            print(f"  📅 Processing PG Semester {semester_num}...")
            
            for course_data in courses_data:
                # Find the course
                course = Course.query.filter_by(code=course_data['code']).first()
                if not course:
                    print(f"    ❌ Course {course_data['code']} not found")
                    continue
                
                # Check if course offering already exists
                existing_offering = CourseOffering.query.filter_by(
                    course_id=course.id,
                    semester_id=semester.id
                ).first()
                
                if not existing_offering:
                    # Assign random faculty
                    faculty = random.choice(pg_faculties)
                    
                    # Set max students based on course type
                    max_students = 25 if course_data['category'] == 'Lab' else 30
                    
                    offering = CourseOffering(
                        course_id=course.id,
                        semester_id=semester.id,
                        faculty_id=faculty.id,
                        max_students=max_students
                    )
                    db.session.add(offering)
                    course_offerings_added += 1
                    print(f"    ➕ Added offering: {course_data['code']} - {faculty.name} (Max: {max_students})")
                else:
                    print(f"    ⚠️  Offering already exists: {course_data['code']}")
        
        db.session.commit()
        print(f"✅ Added {course_offerings_added} PG course offerings")
        
        # 6. Summary
        print("\n" + "="*60)
        print("📊 PG DATA POPULATION SUMMARY")
        print("="*60)
        print(f"📚 Subjects: {len(pg_subjects)}")
        print(f"📖 Courses: {len(pg_courses)}")
        print(f"👨‍🏫 Faculty: {len(pg_faculties)}")
        print(f"🏢 Rooms: {len(pg_rooms)}")
        print(f"📋 Course Offerings: {course_offerings_added}")
        print("\n🎉 PG data population completed successfully!")
        print("\n🔗 You can now generate timetables for PG programs!")

if __name__ == "__main__":
    populate_pg_data()
