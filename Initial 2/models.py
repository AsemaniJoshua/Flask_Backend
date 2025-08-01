# Importing the necessary modules
from app import db
from flask_login import UserMixin

# Creating the database tables which will later on be the database tables
class Person(db.Model):
    # # defining the table name
    # __tablename__ = "person"
    
    # Creating the columns
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.Text, nullable=False)
    age = db.Column(db.Integer)
    
    
    # defining the representative function
    def __repr__(self) -> str:
        return f"Person with {self.full_name} and {self.age}"
    
    
    


class User(db.Model, UserMixin):
    __tablename__ = "users"
    
    # creating the columns
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, nullable=False)
    password = db.Column(db.String, nullable=False)
    role = db.Column(db.String)
    description = db.Column(db.String)
    
    
    # defining the representative function
    def __repr__(self) -> str:
        return f"<User: Username:{self.username} Role:{self.role}>"