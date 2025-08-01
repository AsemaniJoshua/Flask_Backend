# Importing the necessary modules
from flask import render_template, request, redirect, url_for, session, jsonify
from models import User, Person
from flask_login import login_required, current_user, logout_user, login_user


# Creating a function for all routes to avoid circular imports
def registered_routes(app, db, bcrypt):
    
    # Creating a home route
    @app.route("/", methods=["GET", "POST"])
    def home():
        if request.method == "GET":
            print("GET request received - loading page")  # Debug log
            persons = Person.query.all()
            print(f"Found {len(persons)} persons in database")  # Debug log
            return render_template("index.html", persons=persons)
        elif request.method =="POST":
            print("POST request received")  # Debug log
            print(f"Form data: {request.form}")  # Debug log
            if "full_name" in request.form.keys() and "age" in request.form.keys():
                name = request.form["full_name"]
                age = int(request.form["age"])
                print(f"Creating new user: {name}, {age}")  # Debug log
                
                new_user = Person(full_name=name, age=age)
                
                # Adding the user to the database session
                db.session.add(new_user)
                db.session.commit()
                
                # Redirect to GET request instead of rendering template directly
                return redirect(url_for('home'))
            
            else:
                print("Missing form data")  # Debug log
                return "Requested data keys were not found", 404
        else:
            return "Method Not Allowed", 404
        
        
        
    # Delete Route
    @app.route("/delete/<id>", methods=["DELETE"])
    def delete(id):
        person = Person.query.filter(Person.id == id).first()
        
        if person:
            # delete the user and saving it
            db.session.delete(person)
            db.session.commit()
            
            # Return success response for AJAX
            return {"success": True}, 200
        else:
            return "Person not found", 404
    
    
    # Details Route
    @app.route("/details/<id>")
    def details(id):
        person = Person.query.filter(Person.id == id).first()

        return render_template("details.html", person=person), 200
    
    
    # Texting user Authentication
    @app.route("/testing_auth", methods=["GET"])
    def auth():
        if request.method == "GET":
            return render_template("auth.html"), 200
        else:
            return "Method Not Allowed", 404
        
        
    # Login Route
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "GET":
            return render_template("login.html"), 200
        elif request.method == "POST":
            if "username" in request.form.keys() and "password" in request.form.keys():
                username = request.form["username"]
                password = request.form["password"]
                
                user = User.query.filter(User.username == username).first()
                
                if bcrypt.check_password_hash(user.password, password):
                    session["id"] = user.id
                    session["username"] = user.username
                    login_user(user)
                    return redirect(url_for("auth"))
                else:
                    return jsonify({"success": False,
                                    "message": "Invalid Username or Password"
                                    }), 404
            
            else:
                return jsonify({"success": False,
                                "message": "No data was sent or required fields missing"
                                }), 404
                
                
        else:
            return "Method Not Allowed", 404
                    
                
                
                
    # Logout Route
    @app.route("/logout")
    def logout():
        logout_user()
        return render_template("auth.html")
    
    
    # Secure Route
    @app.route("/secure")
    @login_required
    def secure():
        return jsonify({
            "success": True,
            "message": "You are an authorized user"
        }), 200
        
                
    # Sign up Route
    @app.route("/signup", methods=["GET", "POST"])
    def signup():
        if request.method == "GET":
            return render_template("signup.html"), 200
        elif request.method == "POST":
            if "username" in request.form.keys() and "password" in request.form.keys():
                username = request.form["username"]
                password = request.form["password"]
                role = request.form["role"]
                description = request.form["description"]
                
                # Hashing the password
                hashed_password = bcrypt.generate_password_hash(password)
                
                # Trying to insert data in database
                new_user = User(username=username, password=hashed_password, role=role, description=description)
                
                # Add to database sesion
                db.session.add(new_user)
                
                # Saving the changes to the database
                db.session.commit()
                
                # Redirecting the user to login
                return redirect(url_for("login"))
            else:
                return jsonify({"success": False,
                                "message": "No data was sent or required fields missing"
                            }), 404                
        else:
            return "Method Not Allowed", 404