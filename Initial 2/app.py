# Import necessary models
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# Create the database object
db = SQLAlchemy()

# Define the function to create the app to avoid circular imports
def create_app():
    # App instance
    app = Flask(__name__, template_folder="templates")
    # Configuring the app with a database
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///./test.db"
    # Giving the app a secret key for sessions
    app.secret_key = "Some Key"
    
    
    # Initializing the database to use the credentials specified in the app configuration and other initializations
    db.init_app(app)
    login_manager = LoginManager()
    login_manager.init_app(app)
    bcrypt = Bcrypt(app)
    
    
    # Importing Database tables or classes from the models file
    from models import User 
    
    # Function to load the user for login manager
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    
    # Function to check for authorized login or users
    @login_manager.unauthorized_handler
    def unauthorized_callback():
        return "Unauthorized", 403
    
    # A space to make other imports like routes
    from routes import registered_routes
    registered_routes(app, db, bcrypt)
    
    
    # Migrating the app so that the connection will work and the database will know the object that will be communicating with it and the tables and columns will be created
    migrate = Migrate(app, db)
    
    return app
    
        
    
    
