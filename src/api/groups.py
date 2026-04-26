from flask import Blueprint, request, jsonify

groups_bp = Blueprint('groups', __name__)

@groups_bp.route('', methods=['POST'])
def create_group():
    """Create a new group"""
    # TODO: Implement group creation
    return jsonify({'id': 'group123', 'name': 'Roommates'}), 201

@groups_bp.route('', methods=['GET'])
def get_groups():
    """Get user's groups"""
    # TODO: Implement group listing
    return jsonify({'groups': []}), 200

@groups_bp.route('/<group_id>', methods=['GET'])
def get_group_details(group_id):
    """Get group details"""
    # TODO: Implement group details
    return jsonify({'id': group_id, 'name': 'Roommates'}), 200

@groups_bp.route('/<group_id>/members', methods=['POST'])
def add_member(group_id):
    """Add member to group"""
    # TODO: Implement add member
    return jsonify({'message': 'Member added'}), 200

@groups_bp.route('/<group_id>/balances', methods=['GET'])
def get_balances(group_id):
    """Get group balances"""
    # TODO: Implement balance calculation
    return jsonify({'balances': []}), 200
