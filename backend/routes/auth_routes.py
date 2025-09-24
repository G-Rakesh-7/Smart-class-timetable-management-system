from flask import Blueprint, request, jsonify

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
