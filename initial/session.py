from flask import Flask, render_template, make_response, request, session, flash
from werkzeug.wrappers import response

app = Flask(__name__, template_folder="templates", static_folder="static", static_url_path="/")
app.secret_key = "Some Key"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template(template_name_or_list="login.html"), 200
    elif request.method == "POST":
        if request.form and "name" in request.form.keys() and "email" in request.form.keys():
            session["name"] = request.form.get("name")
            session["email"] = request.form["email"]

            if session["name"] == "Ama" and session["email"] == "a@a.com":
                flash("Login Successful!!!")
                response = make_response(render_template(template_name_or_list="login.html", name=session["name"], email=session["email"]))
                response.set_cookie("Cookie_name", "Cookie_Value", expires=60)
                return response, 200
            else:
                flash("Invalid Credentials")
                return render_template(template_name_or_list="login.html")
        else:
            flash("Required Keys are not found!!!")
            return render_template(template_name_or_list="login.html")
    return "Method Not Allowed", 404



@app.route("/logout")
def logout():
    session.clear()
    response = make_response("Logout Successful")
    response.set_cookie("Cookie_name", expires=0)
    return response, 200



if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5555)