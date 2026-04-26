from flask import Blueprint, request, jsonify

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user and send OTP"""
    # TODO: Implement user registration
    return jsonify({'message': 'OTP sent', 'otp_expires_in': 300}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    """Verify OTP and login user"""
    # TODO: Implement OTP verification and JWT generation
    return jsonify({
        'token': 'mock_jwt_token',
        'user': {
            'id': 'user123',
            'name': 'Rohan Kumar',
            'phone_number': '+919876543210'
        }
    }), 200
