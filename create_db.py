from app import app, db
from models import User, Employee, PerformanceReview   # ✅ import your models

with app.app_context():
    db.create_all()
    print("✅ Database tables created successfully")