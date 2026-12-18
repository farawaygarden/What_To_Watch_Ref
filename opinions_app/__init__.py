from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

load_dotenv()

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    from settings import Config
    app.config.from_object(Config)
    
    db.init_app(app)
    
    from .views import bp as main_bp
    app.register_blueprint(main_bp)
    
    from .error_handlers import bp as errors_bp
    app.register_blueprint(errors_bp)

    from .cli_commands import load_opinions_command
    app.cli.add_command(load_opinions_command)
    
    return app

app = create_app()