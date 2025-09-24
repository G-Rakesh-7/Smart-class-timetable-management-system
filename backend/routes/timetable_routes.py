from flask import Blueprint, jsonify, request
from timetable_generator import generate_timetable, get_course_offerings_for_semester, enroll_student

timetable_bp = Blueprint('timetable', __name__)

# Generate timetable API
@timetable_bp.route('/generate', methods=['POST'])
def generate():
    data = request.json or {}
    program = data.get('program')
    semester = data.get('semester')
    
    timetable = generate_timetable(program, semester)
    return jsonify(timetable)

# Get course offerings for semester
@timetable_bp.route('/offerings/<program>/<int:semester>', methods=['GET'])
def get_offerings(program, semester):
    offerings = get_course_offerings_for_semester(program, semester)
    return jsonify(offerings)

# Enroll student in course
@timetable_bp.route('/enroll', methods=['POST'])
def enroll():
    data = request.json
    student_id = data.get('student_id')
    course_offering_id = data.get('course_offering_id')
    
    if not student_id or not course_offering_id:
        return jsonify({"error": "Missing student_id or course_offering_id"}), 400
    
    result = enroll_student(student_id, course_offering_id)
    
    if "error" in result:
        return jsonify(result), 400
    
    return jsonify(result)
