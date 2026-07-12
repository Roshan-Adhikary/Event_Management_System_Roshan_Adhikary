from datetime import date
from flask import Flask, render_template, request, redirect
from config import Config
from database import db, Student, Event, EventRegistration

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


def parse_date(value):
    return date.fromisoformat(value) if value else None


@app.route("/")
def home():
    return render_template("index.html")


# Showing all students
@app.route("/student")
def student():
    students = Student.query.all()
    return render_template("student.html", students=students)


# Add new student records
@app.route("/addstudent", methods=["GET", "POST"])
def addstudent():
    if request.method == "POST":
        student = Student(
            name=request.form["name"],
            email=request.form["email"],
            mobile=request.form["mobile"],
            gender=request.form["gender"],
            birthday=parse_date(request.form["birthday"]),
            address=request.form["address"],
        )
        db.session.add(student)
        db.session.commit()
        return redirect("/student")
    return render_template("addstudent.html")


# update Student
@app.route("/updatestudent/<int:id>", methods=["GET", "POST"])
def updatestudent(id):
    student = Student.query.get_or_404(id)
    if request.method == "POST":
        student.name = request.form["name"]
        student.email = request.form["email"]
        student.mobile = request.form["mobile"]
        student.gender = request.form["gender"]
        student.birthday = parse_date(request.form["birthday"])
        student.address = request.form["address"]
        db.session.commit()
        return redirect("/student")
    return render_template("updatestudent.html", student=student)


# Delete student
@app.route("/deletestudent/<int:id>")
def deletestudent(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect("/student")



#Event
@app.route('/event')
def event():
    events=Event.query.all()
    return render_template('event.html',events=events)

#add event
@app.route('/addevent',methods=['POST','GET'])
def addevent():
    if request.method=="POST":
        event=Event(
        event_name=request.form['name'],
        event_date=parse_date(request.form['date']),
        location=request.form['location']
        )
        db.session.add(event)
        db.session.commit()
        return redirect('/event')
    return render_template('addevent.html')

#update event
@app.route('/updateevent/<int:id>',methods=['GET','POST'])
def updateevent(id):
    event=Event.query.get_or_404(id)
    if request.method=="POST":
        event.event_name=request.form['name']
        event.event_date=parse_date(request.form['date'])
        event.location=request.form['location']
        db.session.commit()
        return redirect('/event')
    return render_template('updateevent.html', event=event)

#delete event
@app.route('/deleteevent/<int:id>')
def deleteevent(id):
    event=Event.query.get_or_404(id)
    db.session.delete(event)
    db.session.commit()
    return redirect('/event')


#Registration
@app.route('/registration')
def registration():
    registrations= EventRegistration.query.all()
    return render_template('registration.html',registrations=registrations)

#Add registration
@app.route('/addregistration' ,methods=["POST","GET"])
def addregistration():
    if request.method=="POST":
        registration=EventRegistration(
            student_id=int(request.form['student_id']),
            event_id=int(request.form['event_id'])
        )
        db.session.add(registration)
        db.session.commit()
        return redirect('/registration')
    return render_template('addregistration.html')

#update registration

@app.route('/updateregistration/<int:id>',methods=['POST','GET'])
def updateregistration(id):
    registration=EventRegistration.query.get_or_404(id)
    if request.method=='POST':
        registration.student_id=int(request.form['student_id'])
        registration.event_id=int(request.form['event_id'])
        db.session.commit()
        return redirect('/registration')
    return render_template('updateregistration.html',registration=registration)


#delete registration
@app.route('/deleteregistration/<int:id>')
def deleteregistration(id):
    registration=EventRegistration.query.get_or_404(id)
    db.session.delete(registration)
    db.session.commit()
    return redirect('/registration')


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
