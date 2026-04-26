import pytest
from src.services.split_calculator import SplitCalculator

class TestSplitCalculator:
    
    def setup_method(self):
        self.calculator = SplitCalculator()
    
    def test_equal_split_basic(self):
        """Test basic equal split among 4 people"""
        amount = 1200.00
        members = ['user1', 'user2', 'user3', 'user4']
        
        result = self.calculator.calculate_equal_split(amount, members)
        
        assert len(result) == 4
        assert sum(s['amount'] for s in result) == amount
        assert all(s['amount'] == 300.00 for s in result)
    
    def test_equal_split_with_rounding(self):
        """Test equal split with rounding (1000 / 3)"""
        amount = 1000.00
        members = ['user1', 'user2', 'user3']
        
        result = self.calculator.calculate_equal_split(amount, members)
        
        assert len(result) == 3
        assert sum(s['amount'] for s in result) == amount
        # First person gets the rounding difference
        assert result[0]['amount'] == 333.34
        assert result[1]['amount'] == 333.33
        assert result[2]['amount'] == 333.33
    
    def test_equal_split_empty_members(self):
        """Test equal split with empty members list"""
        with pytest.raises(ValueError, match="Members list cannot be empty"):
            self.calculator.calculate_equal_split(1000.00, [])
    
    def test_unequal_split_valid(self):
        """Test unequal split with valid amounts"""
        amount = 2000.00
        splits = [
            {'user_id': 'user1', 'amount': 800.00},
            {'user_id': 'user2', 'amount': 1200.00}
        ]
        
        result = self.calculator.calculate_unequal_split(amount, splits)
        
        assert len(result) == 2
        assert result[0]['amount'] == 800.00
        assert result[0]['percentage'] == 40.0
        assert result[1]['amount'] == 1200.00
        assert result[1]['percentage'] == 60.0
    
    def test_unequal_split_invalid_total(self):
        """Test unequal split with incorrect total"""
        amount = 2000.00
        splits = [
            {'user_id': 'user1', 'amount': 800.00},
            {'user_id': 'user2', 'amount': 1000.00}  # Total = 1800, not 2000
        ]
        
        with pytest.raises(ValueError, match="Split total .* must equal expense amount"):
            self.calculator.calculate_unequal_split(amount, splits)
    
    def test_percentage_split_valid(self):
        """Test percentage split with valid percentages"""
        amount = 1000.00
        splits = [
            {'user_id': 'user1', 'percentage': 60.0},
            {'user_id': 'user2', 'percentage': 40.0}
        ]
        
        result = self.calculator.calculate_percentage_split(amount, splits)
        
        assert len(result) == 2
        assert result[0]['amount'] == 600.00
        assert result[1]['amount'] == 400.00
    
    def test_percentage_split_invalid_total(self):
        """Test percentage split with incorrect total"""
        amount = 1000.00
        splits = [
            {'user_id': 'user1', 'percentage': 60.0},
            {'user_id': 'user2', 'percentage': 30.0}  # Total = 90%, not 100%
        ]
        
        with pytest.raises(ValueError, match="Percentages must sum to 100"):
            self.calculator.calculate_percentage_split(amount, splits)
    
    def test_share_split_valid(self):
        """Test share-based split (2:1:1 ratio)"""
        amount = 1000.00
        splits = [
            {'user_id': 'user1', 'shares': 2},
            {'user_id': 'user2', 'shares': 1},
            {'user_id': 'user3', 'shares': 1}
        ]
        
        result = self.calculator.calculate_share_split(amount, splits)
        
        assert len(result) == 3
        assert result[0]['amount'] == 500.00  # 2/4 of 1000
        assert result[1]['amount'] == 250.00  # 1/4 of 1000
        assert result[2]['amount'] == 250.00  # 1/4 of 1000
        assert sum(s['amount'] for s in result) == amount
    
    def test_share_split_zero_shares(self):
        """Test share split with zero total shares"""
        amount = 1000.00
        splits = [
            {'user_id': 'user1', 'shares': 0},
            {'user_id': 'user2', 'shares': 0}
        ]
        
        with pytest.raises(ValueError, match="Total shares must be greater than 0"):
            self.calculator.calculate_share_split(amount, splits)
    
    def test_validate_split_valid(self):
        """Test split validation with correct total"""
        amount = 1000.00
        splits = [
            {'user_id': 'user1', 'amount': 600.00},
            {'user_id': 'user2', 'amount': 400.00}
        ]
        
        assert self.calculator.validate_split(amount, splits) is True
    
    def test_validate_split_invalid(self):
        """Test split validation with incorrect total"""
        amount = 1000.00
        splits = [
            {'user_id': 'user1', 'amount': 600.00},
            {'user_id': 'user2', 'amount': 300.00}  # Total = 900
        ]
        
        assert self.calculator.validate_split(amount, splits) is False
