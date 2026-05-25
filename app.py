from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from common.database_utils import db
import os

load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URI")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)

from routes.todo_routes import todo_bp
app.register_blueprint(todo_bp, url_prefix='/api')   

if __name__ == '__main__':
    app.run(debug=True)

