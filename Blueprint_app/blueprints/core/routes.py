from flask import render_template, Blueprint

# creating the main Blueprint
core = Blueprint("core", __name__, template_folder="templates")

# creating route for index page
@core.route("/", methods=["GET"])
def index():
    return render_template("core/index.html")