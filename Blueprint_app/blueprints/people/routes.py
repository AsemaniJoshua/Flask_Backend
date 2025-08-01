from Blueprint_app.app import db
from Blueprint_app.blueprints.people.models import People
from flask import Blueprint, request, jsonify, url_for, render_template, redirect

# creating the people BluePrint
people = Blueprint("people", __name__, template_folder="templates")

# creating route for people index
@people.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        people_list = People.query.all()
        return render_template("people/index.html", people=people_list)
    elif request.method == "POST":
        name = request.form.get("name")
        age = request.form.get("age")
        new_person = People(name=name, age=age)
        db.session.add(new_person)
        db.session.commit()
        return redirect(url_for("people.index"))
