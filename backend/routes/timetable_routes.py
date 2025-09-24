from flask import Blueprint, jsonify
from timetable_generator import generate_timetable

timetable_bp = Blueprint('timetable', __name__)

# Generate timetable API
@timetable_bp.route('/generate', methods=['POST'])
def generate():
    timetable = generate_timetable()
    return jsonify(timetable)
