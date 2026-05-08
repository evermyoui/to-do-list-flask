from flask import Flask
from extensions import db, ma
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)

    @app.route("/hello")
    def hello():
        return {
            "message" : "hello world"
        }
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)