from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from config import Config
from models import db, Employee, PerformanceReview, User
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Dashboard
@app.route('/')
@login_required
def dashboard():
    employees = Employee.query.all()
    return render_template('dashboard.html', employees=employees)

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

# Logout
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Add Employee
@app.route('/employee/add', methods=['POST'])
@login_required
def add_employee():
    name = request.form['name']
    role = request.form['role']
    department = request.form['department']
    email = request.form['email']
    phone = request.form['phone']
    new_emp = Employee(name=name, role=role, department=department, email=email, phone=phone)
    db.session.add(new_emp)
    db.session.commit()
    flash('Employee added successfully')
    return redirect(url_for('dashboard'))

# Update Employee
@app.route('/employee/update/<int:id>', methods=['POST'])
@login_required
def update_employee(id):
    emp = Employee.query.get_or_404(id)
    emp.name = request.form['name']
    emp.role = request.form['role']
    emp.department = request.form['department']
    emp.email = request.form['email']
    emp.phone = request.form['phone']
    db.session.commit()
    flash('Employee updated successfully')
    return redirect(url_for('dashboard'))

# Delete Employee
@app.route('/employee/delete/<int:id>')
@login_required
def delete_employee(id):
    emp = Employee.query.get_or_404(id)
    db.session.delete(emp)
    db.session.commit()
    flash('Employee deleted successfully')
    return redirect(url_for('dashboard'))

# Add Performance Review
@app.route('/review/add/<int:emp_id>', methods=['POST'])
@login_required
def add_review(emp_id):
    rating = int(request.form['rating'])
    feedback = request.form['feedback']
    goals = request.form['goals']
    review = PerformanceReview(employee_id=emp_id, rating=rating, feedback=feedback, goals=goals, review_date=date.today())
    db.session.add(review)
    db.session.commit()
    flash('Review added successfully')
    return redirect(url_for('dashboard'))

# View All Reviews
@app.route('/reviews')
@login_required
def reviews():
    all_reviews = PerformanceReview.query.all()
    return render_template('reviews.html', reviews=all_reviews)

if __name__ == '__main__':
    app.run(debug=True)