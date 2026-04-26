from flask import Blueprint, request, jsonify
from datetime import datetime
from services.split_calculator import SplitCalculator

expenses_bp = Blueprint('expenses', __name__)
split_calculator = SplitCalculator()

@expenses_bp.route('', methods=['POST'])
def create_expense():
    """
    Create a new expense with splits
    
    Request Body:
    {
        "group_id": "507f1f77bcf86cd799439012",
        "description": "Dinner at restaurant",
        "amount": 1200.00,
        "category": "food",
        "date": "2024-01-20T18:30:00Z",
        "payers": [{"user_id": "user1", "amount": 1200.00}],
        "split_type": "equal",
        "split_among": ["user1", "user2", "user3", "user4"]
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['group_id', 'description', 'amount', 'split_type']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'error': {
                        'code': 'INVALID_REQUEST',
                        'message': f'Missing required field: {field}',
                        'field': field
                    }
                }), 400
        
        # Validate amount
        if data['amount'] <= 0:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Amount must be greater than 0',
                    'field': 'amount'
                }
            }), 400
        
        # Calculate splits based on type
        split_type = data['split_type']
        amount = data['amount']
        
        if split_type == 'equal':
            if 'split_among' not in data:
                return jsonify({
                    'error': {
                        'code': 'INVALID_REQUEST',
                        'message': 'split_among required for equal split',
                        'field': 'split_among'
                    }
                }), 400
            
            splits = split_calculator.calculate_equal_split(
                amount,
                data['split_among']
            )
        
        elif split_type == 'unequal':
            if 'splits' not in data:
                return jsonify({
                    'error': {
                        'code': 'INVALID_REQUEST',
                        'message': 'splits required for unequal split',
                        'field': 'splits'
                    }
                }), 400
            
            splits = split_calculator.calculate_unequal_split(
                amount,
                data['splits']
            )
        
        elif split_type == 'percentage':
            if 'splits' not in data:
                return jsonify({
                    'error': {
                        'code': 'INVALID_REQUEST',
                        'message': 'splits required for percentage split',
                        'field': 'splits'
                    }
                }), 400
            
            splits = split_calculator.calculate_percentage_split(
                amount,
                data['splits']
            )
        
        elif split_type == 'shares':
            if 'splits' not in data:
                return jsonify({
                    'error': {
                        'code': 'INVALID_REQUEST',
                        'message': 'splits required for share split',
                        'field': 'splits'
                    }
                }), 400
            
            splits = split_calculator.calculate_share_split(
                amount,
                data['splits']
            )
        
        else:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': f'Invalid split_type: {split_type}',
                    'field': 'split_type'
                }
            }), 400
        
        # Create expense document
        expense = {
            'group_id': data['group_id'],
            'description': data['description'],
            'amount': amount,
            'currency': data.get('currency', 'INR'),
            'category': data.get('category', 'other'),
            'date': data.get('date', datetime.utcnow().isoformat()),
            'created_by': data.get('created_by', 'user1'),  # Mock user for now (TODO: Get from JWT)
            'created_at': datetime.utcnow().isoformat(),
            'payers': data['payers'],
            'splits': splits,
            'split_type': split_type,
            'notes': data.get('notes', ''),
            'is_deleted': False
        }
        
        # TODO: Save to database
        # expense_id = db.expenses.insert_one(expense).inserted_id
        
        # TODO: Trigger async jobs
        # - Update balances
        # - Send notifications
        
        return jsonify({
            'id': '507f1f77bcf86cd799439020',  # Mock ID
            'group_id': expense['group_id'],
            'description': expense['description'],
            'amount': expense['amount'],
            'splits': splits,
            'created_at': expense['created_at']
        }), 201
    
    except ValueError as e:
        return jsonify({
            'error': {
                'code': 'INVALID_REQUEST',
                'message': str(e)
            }
        }), 400
    
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while creating expense'
            }
        }), 500


@expenses_bp.route('', methods=['GET'])
def get_expenses():
    """
    Get list of expenses with filters
    
    Query Parameters:
    - group_id: Filter by group
    - category: Filter by category
    - from_date: Start date (ISO 8601)
    - to_date: End date (ISO 8601)
    - page: Page number (default: 1)
    - limit: Items per page (default: 20)
    """
    try:
        # Get query parameters
        group_id = request.args.get('group_id')
        category = request.args.get('category')
        from_date = request.args.get('from_date')
        to_date = request.args.get('to_date')
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        
        # TODO: Build query and fetch from database
        # query = {'is_deleted': False}
        # if group_id:
        #     query['group_id'] = group_id
        # if category:
        #     query['category'] = category
        
        # Mock response
        expenses = [
            {
                'id': '507f1f77bcf86cd799439020',
                'group_id': group_id or '507f1f77bcf86cd799439012',
                'group_name': 'Roommates',
                'description': 'Dinner at restaurant',
                'amount': 1200.00,
                'category': 'food',
                'date': '2024-01-20T18:30:00Z',
                'created_by': {
                    'id': 'user1',
                    'name': 'Rohan Kumar'
                },
                'your_share': 300.00,
                'is_settled': False
            }
        ]
        
        return jsonify({
            'expenses': expenses,
            'pagination': {
                'page': page,
                'limit': limit,
                'total': 1,
                'pages': 1
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching expenses'
            }
        }), 500


@expenses_bp.route('/<expense_id>', methods=['GET'])
def get_expense_details(expense_id):
    """Get detailed information about a specific expense"""
    try:
        # TODO: Fetch from database
        # expense = db.expenses.find_one({'_id': expense_id, 'is_deleted': False})
        
        # Mock response
        expense = {
            'id': expense_id,
            'group_id': '507f1f77bcf86cd799439012',
            'description': 'Dinner at restaurant',
            'amount': 1200.00,
            'category': 'food',
            'date': '2024-01-20T18:30:00Z',
            'created_by': {
                'id': 'user1',
                'name': 'Rohan Kumar'
            },
            'payers': [
                {
                    'user_id': 'user1',
                    'name': 'Rohan Kumar',
                    'amount': 1200.00
                }
            ],
            'splits': [
                {
                    'user_id': 'user1',
                    'name': 'Rohan Kumar',
                    'amount': 300.00,
                    'percentage': 25.0,
                    'is_settled': True
                },
                {
                    'user_id': 'user2',
                    'name': 'Amit Sharma',
                    'amount': 300.00,
                    'percentage': 25.0,
                    'is_settled': False
                }
            ],
            'created_at': '2024-01-20T18:35:00Z'
        }
        
        return jsonify(expense), 200
    
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching expense'
            }
        }), 500
