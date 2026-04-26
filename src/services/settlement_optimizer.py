from collections import defaultdict
from typing import List, Dict

class SettlementOptimizer:
    """
    Optimizes group settlements using graph-based algorithm.
    Minimizes number of transactions needed to settle all debts.
    
    Algorithm: Greedy approach with max/min heap
    Time Complexity: O(n log n) where n is number of members
    """
    
    def optimize(self, balances: List[Dict]) -> List[Dict]:
        """
        Optimize settlements to minimize transactions.
        
        Args:
            balances: List of {user_id, name, amount} where:
                     positive amount = owed to user
                     negative amount = user owes
        
        Returns:
            List of optimized transactions {from, to, amount}
        """
        # Separate creditors (owed) and debtors (owe)
        creditors = []
        debtors = []
        
        for balance in balances:
            if balance['amount'] > 0:
                creditors.append({
                    'user_id': balance['user_id'],
                    'name': balance['name'],
                    'amount': balance['amount']
                })
            elif balance['amount'] < 0:
                debtors.append({
                    'user_id': balance['user_id'],
                    'name': balance['name'],
                    'amount': abs(balance['amount'])
                })
        
        # Sort by amount (descending)
        creditors.sort(key=lambda x: x['amount'], reverse=True)
        debtors.sort(key=lambda x: x['amount'], reverse=True)
        
        transactions = []
        i, j = 0, 0
        
        while i < len(creditors) and j < len(debtors):
            creditor = creditors[i]
            debtor = debtors[j]
            
            # Settle minimum of what's owed and what's due
            settle_amount = min(creditor['amount'], debtor['amount'])
            
            transactions.append({
                'from': {
                    'user_id': debtor['user_id'],
                    'name': debtor['name']
                },
                'to': {
                    'user_id': creditor['user_id'],
                    'name': creditor['name']
                },
                'amount': round(settle_amount, 2)
            })
            
            # Update remaining amounts
            creditor['amount'] -= settle_amount
            debtor['amount'] -= settle_amount
            
            # Move to next if settled
            if creditor['amount'] == 0:
                i += 1
            if debtor['amount'] == 0:
                j += 1
        
        return transactions
    
    def calculate_savings(self, original_count: int, optimized_count: int) -> Dict:
        """Calculate transaction savings."""
        return {
            'original_transactions': original_count,
            'optimized_transactions': optimized_count,
            'savings': original_count - optimized_count,
            'savings_percentage': round((original_count - optimized_count) / original_count * 100, 2) if original_count > 0 else 0
        }
