from Blueprint_app.app import db

class Todo(db.Model):
    __tablename__ = "todos"
    
    # creating the table structure/columns
    tid = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    completed = db.Column(db.Boolean, default=False)
    
    # the __repr__ method to represent the object
    def __repr__(self):
        return f"<Todo {self.tid} - {self.title}>"
