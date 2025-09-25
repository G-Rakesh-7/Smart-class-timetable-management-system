from models import Faculty, Subject, Room, CourseOffering, Enrollment, Program, Semester, Course
from utils.db import db
import random
from collections import defaultdict

DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
TIME_SLOTS = ["9-10","10-11","11-12","12-1","2-3","3-4"]  # Chronological order

def generate_timetable(program=None, semester=None):
    """
    Advanced timetable generator with constraints:
    - No faculty teaches two classes same day/slot
    - A room can host only 1 class per day/slot
    - Prefer rooms with capacity >= enrolled students (or default 60)
    - Uses course offerings and enrollments
    - Shows only courses for the selected semester
    """
    # Initialize empty timetable grid with proper time slot order
    timetable = {day: {slot: "" for slot in TIME_SLOTS} for day in DAYS}
    
    # Track faculty and room availability
    faculty_schedule = defaultdict(set)  # faculty_id -> {(day, slot), ...}
    room_schedule = defaultdict(set)     # room_id -> {(day, slot), ...}
    
    # Get course offerings for the SPECIFIC program/semester only
    if program and semester:
        # Find semester by program and number
        semester_obj = Semester.query.join(Program).filter(
            Program.name == program,
            Semester.number == int(semester)
        ).first()
        
        if not semester_obj:
            return {"error": f"Semester {semester} not found for program {program}"}
        
        # Get ONLY courses for this specific semester
        course_offerings = CourseOffering.query.filter_by(semester_id=semester_obj.id).all()
        print(f"Found {len(course_offerings)} courses for {program} Semester {semester}")
    else:
        return {"error": "Program and semester must be specified"}
    
    if not course_offerings:
        return {"error": f"No course offerings found for {program} Semester {semester}"}
    
    # Get all rooms and faculties
    rooms = Room.query.all()
    faculties = Faculty.query.all()
    
    # Sort rooms by capacity (descending) to prefer larger rooms
    rooms.sort(key=lambda r: r.capacity, reverse=True)
    
    # Process each course offering
    assigned_courses = 0
    for offering in course_offerings:
        if not offering.faculty_id or not offering.course:
            print(f"Skipping {offering.course.name if offering.course else 'Unknown'} - missing faculty or course")
            continue
            
        # Get enrolled students count
        enrolled_count = Enrollment.query.filter_by(course_offering_id=offering.id).count()
        required_capacity = max(enrolled_count, offering.max_students, 60)
        
        # Find suitable room and time slot
        assigned = False
        attempts = 0
        max_attempts = 100  # Increased attempts for better assignment
        
        while not assigned and attempts < max_attempts:
            day = random.choice(DAYS)
            slot = random.choice(TIME_SLOTS)
            
            # Check if faculty is free
            if (day, slot) in faculty_schedule[offering.faculty_id]:
                attempts += 1
                continue
            
            # Find suitable room
            suitable_room = None
            for room in rooms:
                # Check if room is free and has enough capacity
                if ((day, slot) not in room_schedule[room.id] and 
                    room.capacity >= required_capacity):
                    suitable_room = room
                    break
            
            if suitable_room:
                # Assign the class
                faculty_schedule[offering.faculty_id].add((day, slot))
                room_schedule[suitable_room.id].add((day, slot))
                
                # Format: "Course (Faculty) [Room] (Students: X)"
                timetable[day][slot] = (
                    f"{offering.course.name} ({offering.faculty.name}) "
                    f"[{suitable_room.name}] (Students: {enrolled_count})"
                )
                assigned = True
                assigned_courses += 1
                print(f"Assigned: {offering.course.name} to {day} {slot}")
            else:
                attempts += 1
        
        if not assigned:
            print(f"Warning: Could not assign {offering.course.name}")
    
    print(f"Successfully assigned {assigned_courses} out of {len(course_offerings)} courses")
    return timetable

def get_course_offerings_for_semester(program, semester):
    """Get available course offerings for a specific program and semester"""
    semester_obj = Semester.query.join(Program).filter(
        Program.name == program,
        Semester.number == int(semester)
    ).first()
    
    if not semester_obj:
        return []
    
    offerings = CourseOffering.query.filter_by(semester_id=semester_obj.id).all()
    return [
        {
            "id": o.id,
            "course_name": o.course.name,
            "course_code": o.course.code,
            "faculty_name": o.faculty.name if o.faculty else "TBA",
            "max_students": o.max_students,
            "enrolled_count": Enrollment.query.filter_by(course_offering_id=o.id).count()
        }
        for o in offerings
    ]

def enroll_student(student_id, course_offering_id):
    """Enroll a student in a course offering"""
    try:
        # Check if already enrolled
        existing = Enrollment.query.filter_by(
            student_id=student_id,
            course_offering_id=course_offering_id
        ).first()
        
        if existing:
            return {"error": "Student already enrolled in this course"}
        
        # Check capacity
        offering = CourseOffering.query.get(course_offering_id)
        if not offering:
            return {"error": "Course offering not found"}
        
        enrolled_count = Enrollment.query.filter_by(course_offering_id=course_offering_id).count()
        if enrolled_count >= offering.max_students:
            return {"error": "Course is full"}
        
        # Create enrollment
        enrollment = Enrollment(
            student_id=student_id,
            course_offering_id=course_offering_id
        )
        db.session.add(enrollment)
        db.session.commit()
        
        return {"message": "Enrollment successful"}
        
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}
