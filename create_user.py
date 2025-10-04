from app import app, db
from models import User
from werkzeug.security import generate_password_hash

with app.app_context():
    # change values if needed
    username = "admin"
    raw_password = "admin123"   # password you want to use for login

    # check if user already exists
    existing = User.query.filter_by(username=username).first()
    if existing:
        print("⚠️ User already exists. Updating password...")
        existing.password = generate_password_hash(raw_password)
    else:
        user = User(username=username, password=generate_password_hash(raw_password))
        db.session.add(user)

    db.session.commit()
    print(f"✅ User created/updated successfully! Username={username}, Password={raw_password}")
