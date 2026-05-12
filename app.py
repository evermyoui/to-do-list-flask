from flask import Flask
from extensions import db, ma, migrate
from config import Config
from routes.tasks import task_bp
from routes.persons import person_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        db.create_all()

    app.register_blueprint(person_bp)
    app.register_blueprint(task_bp)
    
    @app.errorhandler(404)
    def not_found(e):
        return {
            "message" : "Not found"
        }, 404
    
    @app.errorhandler(500)
    def internal_error(e):
        return {
            "message" : "Something went wrong on server"
        }, 500
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5001)