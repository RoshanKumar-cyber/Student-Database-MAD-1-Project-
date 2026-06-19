from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# telling flask where to create the database file
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///myapp.db'

db = SQLAlchemy(app)

# this is your database TABLE written as a Python class
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)


# create the database tables
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    students = Student.query.all()  # fetch ALL students from DB
    return render_template('home.html', students=students)

@app.route('/add',methods=['GET','POST'])
def add_student():
    # creating a new student and saving to DB
    '''student = Student(name="Rahul", course="IITM BS Data Science")
    db.session.add(student)
    db.session.commit()
    return 'Student added! <a href="/">Go back</a>'''''
    if request.method == 'POST':
        name = request.form['name']
        course = request.form['course']
        student = Student(name=name, course=course)
        db.session.add(student)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = Student.query.get_or_404(id) #find student by id, if not 404
    if request.method == 'POST':
        student.name = request.form['name']
        student.course = request.form['course']
        db.session.commit() #save changes
        return redirect(url_for('home'))
    return render_template('edit.html', student=student)

@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)