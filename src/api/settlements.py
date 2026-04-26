from flask import Blueprint, request, jsonify
from services.settlement_optimizer import SettlementOptimizer

settlements_bp = Blueprint('settlements', __name__)
optimizer = SettlementOptimizer()

@settlements_bp.route('', methods=['POST'])
def record_settlement():
    """Record a settlement payment"""
    # TODO: Implement settlement recording
    return jsonify({'id': 'settlement123', 'status': 'success'}), 201

@settlements_bp.route('', methods=['GET'])
def get_settlements():
    """Get settlement history"""
    # TODO: Implement settlement history
    return jsonify({'settlements': []}), 200

@settlements_bp.route('/optimize/<group_id>', methods=['GET'])
def get_optimized_plan(group_id):
    """Get optimized settlement plan for a group"""
    # TODO: Fetch balances from database
    # balances = fetch_group_balances(group_id)
    
    # Mock balances for demonstration
    balances = [
        {'user_id': 'user1', 'name': 'Rohan', 'amount': 450.00},
        {'user_id': 'user2', 'name': 'Amit', 'amount': -200.00},
        {'user_id': 'user3', 'name': 'Priya', 'amount': -250.00}
    ]
    
    optimized_plan = optimizer.optimize(balances)
    
    return jsonify({
        'group_id': group_id,
        'optimized_transactions': len(optimized_plan),
        'plan': optimized_plan
    }), 200
