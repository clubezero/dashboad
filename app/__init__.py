from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
import os

load_dotenv('.env')
aplication = Flask(__name__)
aplication.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
aplication.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False
aplication.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
aplication.config['UPLOAD_FILES'] = r'static/data'

base = SQLAlchemy(aplication)
mig = Migrate(aplication, base)
login_manager = LoginManager(aplication)
login_manager.login_view = 'home'
bcrypt = Bcrypt(aplication)

from app.routes import home
from app.models import Contacto
from app.models import User

