from models import Faculty, Subject, Room
import random

DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
TIME_SLOTS = ["9-10","10-11","11-12","12-1","2-3","3-4"]

def generate_timetable():
    """
    Simple greedy timetable generator:
    - Randomly assigns subjects, faculty, and room
    - Ensures no same faculty/room clashes
    """
    timetable = {day: {slot: "" for slot in TIME_SLOTS} for day in DAYS}
    
    subjects = Subject.query.all()
    faculties = Faculty.query.all()
    rooms = Room.query.all()

    for subject in subjects:
        classes_to_assign = subject.classes_per_week
        while classes_to_assign > 0:
            day = random.choice(DAYS)
            slot = random.choice(TIME_SLOTS)
            if timetable[day][slot] == "":
                # Randomly select a faculty and room
                faculty = random.choice(faculties)
                room = random.choice(rooms)
                timetable[day][slot] = f"{subject.name} ({faculty.name}) [{room.name}]"
                classes_to_assign -= 1
    return timetable
