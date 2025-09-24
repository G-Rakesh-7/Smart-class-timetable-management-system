from flask import Blueprint, request, jsonify
from models import Student
from utils.db import db
from utils.validators import validate_non_empty_string, validate_positive_integer

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    # For hackathon, simple dummy login
    if username == "admin" and password == "admin":
        return jsonify({"message": "Login successful", "token": "dummy_token"}) 
    return jsonify({"message": "Invalid credentials"}), 401

@auth_bp.route('/signup', methods=['POST'])
def signup():
    try:
        data = request.json
        
        # Validate required fields
        validate_non_empty_string(data.get('name'), 'Name')
        validate_non_empty_string(data.get('email'), 'Email')
        validate_non_empty_string(data.get('phone'), 'Phone')
        validate_non_empty_string(data.get('registrationNumber'), 'Registration Number')
        validate_non_empty_string(data.get('password'), 'Password')
        
        # Check if user already exists
        existing_user = Student.query.filter_by(registration_no=data['registrationNumber']).first()
        if existing_user:
            return jsonify({"message": "Registration number already exists"}), 400
        
        # Create new student
        new_student = Student(
            registration_no=data['registrationNumber'],
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            program=data.get('program', 'UG'),
            password=data['password']  # In production, hash this password
        )
        
        db.session.add(new_student)
        db.session.commit()
        
        return jsonify({"message": "Signup successful"})
        
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "Signup failed"}), 500
