from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from api.auth import auth_bp
from api.groups import groups_bp
from api.expenses import expenses_bp
from api.settlements import settlements_bp

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/v1/auth')
app.register_blueprint(groups_bp, url_prefix='/api/v1/groups')
app.register_blueprint(expenses_bp, url_prefix='/api/v1/expenses')
app.register_blueprint(settlements_bp, url_prefix='/api/v1/settlements')

@app.route('/api/v1/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'service': 'phonepe-split-bill'}), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': {'code': 'NOT_FOUND', 'message': 'Resource not found'}}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': {'code': 'INTERNAL_ERROR', 'message': 'Internal server error'}}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
