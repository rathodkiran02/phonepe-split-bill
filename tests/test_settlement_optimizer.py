import pytest
from src.services.settlement_optimizer import SettlementOptimizer

class TestSettlementOptimizer:
    
    def setup_method(self):
        self.optimizer = SettlementOptimizer()
    
    def test_simple_optimization(self):
        """Test simple case: A owes B"""
        balances = [
            {'user_id': 'user1', 'name': 'Alice', 'amount': 300.00},  # Alice is owed 300
            {'user_id': 'user2', 'name': 'Bob', 'amount': -300.00}    # Bob owes 300
        ]
        
        result = self.optimizer.optimize(balances)
        
        assert len(result) == 1
        assert result[0]['from']['user_id'] == 'user2'
        assert result[0]['to']['user_id'] == 'user1'
        assert result[0]['amount'] == 300.00
    
    def test_circular_debt_optimization(self):
        """Test circular debt: A→B→C→A should result in 0 transactions"""
        balances = [
            {'user_id': 'user1', 'name': 'Alice', 'amount': 0.00},
            {'user_id': 'user2', 'name': 'Bob', 'amount': 0.00},
            {'user_id': 'user3', 'name': 'Charlie', 'amount': 0.00}
        ]
        
        result = self.optimizer.optimize(balances)
        
        assert len(result) == 0
    
    def test_complex_optimization(self):
        """Test complex case with multiple creditors and debtors"""
        balances = [
            {'user_id': 'user1', 'name': 'Alice', 'amount': 450.00},   # Owed 450
            {'user_id': 'user2', 'name': 'Bob', 'amount': -200.00},    # Owes 200
            {'user_id': 'user3', 'name': 'Charlie', 'amount': -100.00}, # Owes 100
            {'user_id': 'user4', 'name': 'David', 'amount': -150.00}   # Owes 150
        ]
        
        result = self.optimizer.optimize(balances)
        
        # Should minimize transactions
        assert len(result) == 3
        
        # Verify total amounts
        total_from = sum(t['amount'] for t in result)
        assert total_from == 450.00
    
    def test_optimization_with_multiple_creditors(self):
        """Test case with multiple people owed money"""
        balances = [
            {'user_id': 'user1', 'name': 'Alice', 'amount': 300.00},
            {'user_id': 'user2', 'name': 'Bob', 'amount': 200.00},
            {'user_id': 'user3', 'name': 'Charlie', 'amount': -500.00}
        ]
        
        result = self.optimizer.optimize(balances)
        
        assert len(result) == 2
        
        # Charlie should pay both Alice and Bob
        assert all(t['from']['user_id'] == 'user3' for t in result)
        
        # Total should equal what Charlie owes
        total = sum(t['amount'] for t in result)
        assert total == 500.00
    
    def test_empty_balances(self):
        """Test with empty balances list"""
        balances = []
        
        result = self.optimizer.optimize(balances)
        
        assert len(result) == 0
    
    def test_all_settled_balances(self):
        """Test when all balances are zero"""
        balances = [
            {'user_id': 'user1', 'name': 'Alice', 'amount': 0.00},
            {'user_id': 'user2', 'name': 'Bob', 'amount': 0.00}
        ]
        
        result = self.optimizer.optimize(balances)
        
        assert len(result) == 0
    
    def test_calculate_savings(self):
        """Test savings calculation"""
        result = self.optimizer.calculate_savings(
            original_count=6,
            optimized_count=3
        )
        
        assert result['original_transactions'] == 6
        assert result['optimized_transactions'] == 3
        assert result['savings'] == 3
        assert result['savings_percentage'] == 50.0
    
    def test_calculate_savings_no_improvement(self):
        """Test savings when no optimization possible"""
        result = self.optimizer.calculate_savings(
            original_count=2,
            optimized_count=2
        )
        
        assert result['savings'] == 0
        assert result['savings_percentage'] == 0.0
    
    def test_rounding_precision(self):
        """Test that amounts are properly rounded to 2 decimal places"""
        balances = [
            {'user_id': 'user1', 'name': 'Alice', 'amount': 333.33},
            {'user_id': 'user2', 'name': 'Bob', 'amount': -333.33}
        ]
        
        result = self.optimizer.optimize(balances)
        
        assert len(result) == 1
        assert result[0]['amount'] == 333.33
