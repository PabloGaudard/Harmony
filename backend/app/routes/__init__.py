from flask import Flask
from app.routes.auth_route import auth_bp
from app.routes.question_route import question_bp
from app.routes.test_route import test_bp
from app.routes.user_route import user_bp
from app.routes.company_route import company_bp
from app.routes.scheduling_route import scheduling_bp
from app.routes.report_route import report_bp
from app.routes.storage_route import storage_bp

def register_routes(app: Flask):
    app.register_blueprint(auth_bp)
    app.register_blueprint(question_bp)
    app.register_blueprint(test_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(company_bp)
    app.register_blueprint(scheduling_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(storage_bp)