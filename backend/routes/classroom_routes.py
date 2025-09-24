from flask import Blueprint, request, jsonify
from models import Faculty, Subject, Room
from utils.db import db

classroom_bp = Blueprint('classroom', __name__)

# Add Faculty
@classroom_bp.route('/add-faculty', methods=['POST'])
def add_faculty():
    data = request.json
    new_faculty = Faculty(name=data['name'], subjects=",".join(data['subjects']))
    db.session.add(new_faculty)
    db.session.commit()
    return jsonify({"message": "Faculty added!"})

# Add Subject
@classroom_bp.route('/add-subject', methods=['POST'])
def add_subject():
    data = request.json
    new_subject = Subject(name=data['name'], classes_per_week=data['classes_per_week'])
    db.session.add(new_subject)
    db.session.commit()
    return jsonify({"message": "Subject added!"})

# Add Room
@classroom_bp.route('/add-room', methods=['POST'])
def add_room():
    data = request.json
    new_room = Room(name=data['name'], capacity=data['capacity'])
    db.session.add(new_room)
    db.session.commit()
    return jsonify({"message": "Room added!"})

# Get all faculties
@classroom_bp.route('/faculties', methods=['GET'])
def get_faculties():
    faculties = Faculty.query.all()
    return jsonify([{"id": f.id, "name": f.name, "subjects": f.subjects.split(",")} for f in faculties])

# Get all subjects
@classroom_bp.route('/subjects', methods=['GET'])
def get_subjects():
    subjects = Subject.query.all()
    return jsonify([{"id": s.id, "name": s.name, "classes_per_week": s.classes_per_week} for s in subjects])

# Get all rooms
@classroom_bp.route('/rooms', methods=['GET'])
def get_rooms():
    rooms = Room.query.all()
    return jsonify([{"id": r.id, "name": r.name, "capacity": r.capacity} for r in rooms])