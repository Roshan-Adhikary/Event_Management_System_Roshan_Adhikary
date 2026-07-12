from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy()



class Student(db.Model):
    __tablename__='students'
    student_id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    email=db.Column(db.String(100), nullable=False)
    mobile=db.Column(db.String(20))
    gender=db.Column(db.String(20))
    address=db.Column(db.String(200))
    birthday=db.Column(db.Date)

class Event(db.Model):
    __tablename__='events'
    event_id=db.Column(db.Integer, primary_key=True)
    event_name=db.Column(db.String(100), nullable=False)
    event_date=db.Column(db.Date, nullable=False)
    location=db.Column(db.String(100), nullable=False)


class EventRegistration(db.Model):
    __tablename__='event_registrations'
    registration_id=db.Column(db.Integer, primary_key=True)
    student_id= db.Column(db.Integer,db.ForeignKey("students.student_id"), nullable=False)
    event_id=db.Column(db.Integer,db.ForeignKey('events.event_id'), nullable=False)



