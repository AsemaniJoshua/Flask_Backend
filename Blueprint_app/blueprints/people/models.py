from Blueprint_app.app import db

class People(db.Model):
    __tablename__ = "people"
    
    # creating the table structure/columns
    pid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    
    # the __repr__ method to represent the object
    def __repr__(self):
        return f"<Person {self.pid} - {self.name}, Age: {self.age}>"