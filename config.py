import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret'

    # IMPORTANT: update the values below
    DB_USER = 'root'                 # ← put your MySQL username here
    DB_PASSWORD = 'Venky@387'    # ← put your MySQL password here (or leave empty '' if none)
    DB_HOST = 'localhost'
    DB_PORT = 3306                   # default MySQL port (change only if you use a different port)
    DB_NAME = 'employee_tracker'

    # Proper SQLAlchemy URI (do not put any stray numbers before the @)
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:Venky%40387@localhost:3306/employee_tracker"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
