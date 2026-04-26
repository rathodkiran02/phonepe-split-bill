"""
Test Script for PhonePe Split Bill API
Run this after starting the server with: python src/app.py
"""

import requests
import json

BASE_URL = "http://localhost:5000/api/v1"

def print_response(title, response):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"TEST: {title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))
    print(f"{'='*60}\n")

def test_health_check():
    """Test 1: Health Check"""
    response = requests.get(f"{BASE_URL}/health")
    print_response("Health Check", response)
    return response.status_code == 200

def test_create_expense_equal_split():
    """Test 2: Create Expense with Equal Split"""
    data = {
        "group_id": "group123",
        "description": "Dinner at Barbeque Nation",
        "amount": 1200.00,
        "category": "food",
        "split_type": "equal",
        "split_among": ["user1", "user2", "user3", "user4"],
        "payers": [{"user_id": "user1", "amount": 1200.00}],
        "created_by": "user1"
    }
    
    response = requests.post(
        f"{BASE_URL}/expenses",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print_response("Create Expense - Equal Split", response)
    return response.status_code == 201

def test_create_expense_unequal_split():
    """Test 3: Create Expense with Unequal Split"""
    data = {
        "group_id": "group123",
        "description": "Groceries",
        "amount": 2000.00,
        "category": "groceries",
        "split_type": "unequal",
        "splits": [
            {"user_id": "user1", "amount": 800.00},
            {"user_id": "user2", "amount": 1200.00}
        ],
        "payers": [{"user_id": "user1", "amount": 2000.00}],
        "created_by": "user1"
    }
    
    response = requests.post(
        f"{BASE_URL}/expenses",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print_response("Create Expense - Unequal Split", response)
    return response.status_code == 201

def test_create_expense_percentage_split():
    """Test 4: Create Expense with Percentage Split"""
    data = {
        "group_id": "group123",
        "description": "Trip to Goa",
        "amount": 10000.00,
        "category": "travel",
        "split_type": "percentage",
        "splits": [
            {"user_id": "user1", "percentage": 40.0},
            {"user_id": "user2", "percentage": 30.0},
            {"user_id": "user3", "percentage": 30.0}
        ],
        "payers": [{"user_id": "user1", "amount": 10000.00}],
        "created_by": "user1"
    }
    
    response = requests.post(
        f"{BASE_URL}/expenses",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print_response("Create Expense - Percentage Split", response)
    return response.status_code == 201

def test_create_expense_share_split():
    """Test 5: Create Expense with Share Split"""
    data = {
        "group_id": "group123",
        "description": "Pizza Party",
        "amount": 1000.00,
        "category": "food",
        "split_type": "shares",
        "splits": [
            {"user_id": "user1", "shares": 2},
            {"user_id": "user2", "shares": 1},
            {"user_id": "user3", "shares": 1}
        ],
        "payers": [{"user_id": "user1", "amount": 1000.00}],
        "created_by": "user1"
    }
    
    response = requests.post(
        f"{BASE_URL}/expenses",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print_response("Create Expense - Share Split", response)
    return response.status_code == 201

def test_get_expenses():
    """Test 6: Get Expenses List"""
    response = requests.get(f"{BASE_URL}/expenses?group_id=group123")
    print_response("Get Expenses List", response)
    return response.status_code == 200

def test_get_expense_details():
    """Test 7: Get Expense Details"""
    response = requests.get(f"{BASE_URL}/expenses/expense123")
    print_response("Get Expense Details", response)
    return response.status_code == 200

def test_optimized_settlement():
    """Test 8: Get Optimized Settlement Plan"""
    response = requests.get(f"{BASE_URL}/settlements/optimize/group123")
    print_response("Optimized Settlement Plan", response)
    return response.status_code == 200

def test_invalid_expense():
    """Test 9: Create Invalid Expense (should fail)"""
    data = {
        "group_id": "group123",
        "description": "Invalid",
        "amount": -100.00,  # Negative amount - should fail
        "split_type": "equal",
        "split_among": ["user1"],
        "payers": [{"user_id": "user1", "amount": -100.00}]
    }
    
    response = requests.post(
        f"{BASE_URL}/expenses",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print_response("Create Invalid Expense (Expected to Fail)", response)
    return response.status_code == 400

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("PHONEPE SPLIT BILL - API TEST SUITE")
    print("="*60)
    print("Make sure the server is running: python src/app.py")
    print("="*60 + "\n")
    
    tests = [
        ("Health Check", test_health_check),
        ("Equal Split", test_create_expense_equal_split),
        ("Unequal Split", test_create_expense_unequal_split),
        ("Percentage Split", test_create_expense_percentage_split),
        ("Share Split", test_create_expense_share_split),
        ("Get Expenses", test_get_expenses),
        ("Get Expense Details", test_get_expense_details),
        ("Optimized Settlement", test_optimized_settlement),
        ("Invalid Expense", test_invalid_expense),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            passed = test_func()
            results.append((name, "✅ PASSED" if passed else "❌ FAILED"))
        except Exception as e:
            results.append((name, f"❌ ERROR: {str(e)}"))
    
    # Print summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    for name, result in results:
        print(f"{name:.<40} {result}")
    print("="*60 + "\n")
    
    passed = sum(1 for _, r in results if "✅" in r)
    total = len(results)
    print(f"Tests Passed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! Your API is working correctly!")
    else:
        print("\n⚠️  Some tests failed. Check the output above for details.")

if __name__ == "__main__":
    run_all_tests()
