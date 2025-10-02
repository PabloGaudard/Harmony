from flask import Flask, jsonify
from datetime import datetime, timedelta
from flask_jwt_extended import JWTManager
from app.models import db
from flask_migrate import Migrate
from app.routes import register_routes
from flask_cors import CORS

app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "*"}})

# JWT
app.config['JWT_SECRET_KEY'] = 'S3cr3t!JwT_K3y$9x7b#P@&mQvZrY^2w'
# app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)
jwt = JWTManager(app)

# MySQL database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://appevo22:Renove059#@162.241.63.4/appevo22_harmony?charset=utf8mb4&collation=utf8mb4_general_ci'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_pre_ping': True,
    'pool_size': 10,
    'pool_recycle': 300,
}

# Initialize extensions with app
db.init_app(app)
migrate = Migrate(app, db)

# Register routes
register_routes(app)

# Health check route
@app.route('/', methods=['GET'])
def health():
    
    time = datetime.now()
    
    return jsonify({
        "status": "ok",
        "message": "Application is running",
        "version":1.0,
        "time": time
    }), 200