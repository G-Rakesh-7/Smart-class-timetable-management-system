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

class Timetable(db.Model):
    __tablename__ = "timetable"
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(20))
    time_slot = db.Column(db.String(20))
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'))
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculties.id'))
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'))

    subject = db.relationship("Subject")
    faculty = db.relationship("Faculty")
    room = db.relationship("Room")
