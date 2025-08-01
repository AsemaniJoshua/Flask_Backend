from Blueprint_app.app import db
from Blueprint_app.blueprints.todos.models import Todo

from flask import Blueprint, request, jsonify, url_for, render_template, redirect

# creating the todo BluePrint
todos = Blueprint("todos", __name__, template_folder="templates")

# creating route
@todos.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        todos = Todo.query.all()
        return render_template("todos/index.html", todos=todos)
    elif request.method == "POST":
        title = request.form.get("title")
        new_todo = Todo(title=title)
        db.session.add(new_todo)
        db.session.commit()
        return redirect(url_for("todos.index"))