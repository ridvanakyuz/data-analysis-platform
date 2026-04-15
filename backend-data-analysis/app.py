from flask import Flask
from flask_cors import CORS
from config import Config
from routes.upload import upload_bp
from routes.analysis import analysis_bp
from routes.export import export_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Config.init_app(app)

    CORS(app, resources={r"/api/*": {"origins": ["http://localhost:3000", "http://127.0.0.1:3000"]}})

    app.register_blueprint(upload_bp, url_prefix='/api')
    app.register_blueprint(analysis_bp, url_prefix='/api')
    app.register_blueprint(export_bp, url_prefix='/api')

    @app.route('/api/health')
    def health():
        return {'status': 'ok', 'message': 'Data Analysis Platform API'}

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
