from typing import List, Dict

class SplitCalculator:
    """
    Handles different types of expense splitting logic.
    Supports: equal, unequal, percentage, and share-based splits.
    """
    
    def calculate_equal_split(self, amount: float, members: List[str]) -> List[Dict]:
        """
        Split amount equally among all members.
        
        Args:
            amount: Total expense amount
            members: List of user IDs
        
        Returns:
            List of {user_id, amount, percentage}
        """
        if not members:
            raise ValueError("Members list cannot be empty")
        
        per_person = round(amount / len(members), 2)
        
        # Handle rounding difference
        total_split = per_person * len(members)
        diff = round(amount - total_split, 2)
        
        splits = []
        for i, user_id in enumerate(members):
            split_amount = per_person
            # Add difference to first person
            if i == 0 and diff != 0:
                split_amount += diff
            
            splits.append({
                'user_id': user_id,
                'amount': round(split_amount, 2),
                'percentage': round((split_amount / amount) * 100, 2)
            })
        
        return splits
    
    def calculate_unequal_split(self, amount: float, splits: List[Dict]) -> List[Dict]:
        """
        Validate and calculate unequal splits.
        
        Args:
            amount: Total expense amount
            splits: List of {user_id, amount}
        
        Returns:
            List of {user_id, amount, percentage}
        """
        total_split = sum(s['amount'] for s in splits)
        
        if round(total_split, 2) != round(amount, 2):
            raise ValueError(f"Split total ({total_split}) must equal expense amount ({amount})")
        
        result = []
        for split in splits:
            result.append({
                'user_id': split['user_id'],
                'amount': round(split['amount'], 2),
                'percentage': round((split['amount'] / amount) * 100, 2)
            })
        
        return result
    
    def calculate_percentage_split(self, amount: float, splits: List[Dict]) -> List[Dict]:
        """
        Calculate splits based on percentages.
        
        Args:
            amount: Total expense amount
            splits: List of {user_id, percentage}
        
        Returns:
            List of {user_id, amount, percentage}
        """
        total_percentage = sum(s['percentage'] for s in splits)
        
        if round(total_percentage, 2) != 100.0:
            raise ValueError(f"Percentages must sum to 100, got {total_percentage}")
        
        result = []
        total_allocated = 0
        
        for i, split in enumerate(splits):
            if i == len(splits) - 1:
                # Last person gets remaining amount to handle rounding
                split_amount = round(amount - total_allocated, 2)
            else:
                split_amount = round((split['percentage'] / 100) * amount, 2)
                total_allocated += split_amount
            
            result.append({
                'user_id': split['user_id'],
                'amount': split_amount,
                'percentage': round(split['percentage'], 2)
            })
        
        return result
    
    def calculate_share_split(self, amount: float, splits: List[Dict]) -> List[Dict]:
        """
        Calculate splits based on shares (e.g., 2:1:1 ratio).
        
        Args:
            amount: Total expense amount
            splits: List of {user_id, shares}
        
        Returns:
            List of {user_id, amount, percentage}
        """
        total_shares = sum(s['shares'] for s in splits)
        
        if total_shares == 0:
            raise ValueError("Total shares must be greater than 0")
        
        result = []
        total_allocated = 0
        
        for i, split in enumerate(splits):
            if i == len(splits) - 1:
                # Last person gets remaining amount
                split_amount = round(amount - total_allocated, 2)
            else:
                split_amount = round((split['shares'] / total_shares) * amount, 2)
                total_allocated += split_amount
            
            percentage = (split['shares'] / total_shares) * 100
            
            result.append({
                'user_id': split['user_id'],
                'amount': split_amount,
                'percentage': round(percentage, 2),
                'shares': split['shares']
            })
        
        return result
    
    def validate_split(self, amount: float, splits: List[Dict]) -> bool:
        """Validate that splits sum to total amount."""
        total = sum(s['amount'] for s in splits)
        return round(total, 2) == round(amount, 2)
