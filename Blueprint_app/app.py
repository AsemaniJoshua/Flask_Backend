from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


db = SQLAlchemy()

def create_app():
    app = Flask(__name__, template_folder="templates")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///./blueprint.db"
    app.secret_key = "Some Key"
    # db initialization
    db.init_app(app)
    
    # import and register blueprints
    from Blueprint_app.blueprints.core.routes import core
    from Blueprint_app.blueprints.people.routes import people
    from Blueprint_app.blueprints.todos.routes import todos
    app.register_blueprint(core, url_prefix="/")
    app.register_blueprint(people, url_prefix="/people")
    app.register_blueprint(todos, url_prefix="/todos")
    
    # db migrations
    migrate = Migrate(app, db)
    return app