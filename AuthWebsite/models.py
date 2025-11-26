from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class Person(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(80), nullable=False)
    password = db.Column(db.String(80), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    mobile = db.Column(db.String(20), nullable=False, unique=True)
    cnic = db.Column(db.String(20), nullable=False, unique=True)

    # ADD THIS CONSTRUCTOR
    def __init__(self, name, email, password, age, mobile, cnic):
        self.name = name
        self.email = email
        self.password = password
        self.age = age
        self.mobile = mobile
        self.cnic = cnic

    def __repr__(self):
        return f'THE ID IS {self.id}, NAME = {self.name} EMAIL = {self.email} AND AGE IS {self.age}'

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)