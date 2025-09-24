from flask import Flask
from flask_cors import CORS
import os
from utils.db import db
from routes.auth_routes import auth_bp
from routes.classroom_routes import classroom_bp
from routes.timetable_routes import timetable_bp

app = Flask(__name__)
CORS(app)

# Database connection: use DATABASE_URL if provided, else fallback to local SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'sqlite:///timetable.db'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(classroom_bp, url_prefix='/api/classroom')
app.register_blueprint(timetable_bp, url_prefix='/api/timetable')

if __name__ == "__main__":
    # Ensure tables exist at startup (Flask 2.3+ removed before_first_request)
    with app.app_context():
        db.create_all()
    app.run(debug=True, host="0.0.0.0", port=int(os.getenv('PORT', 5000)))
