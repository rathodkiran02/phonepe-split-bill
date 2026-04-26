# Troubleshooting Guide

## Common Issues & Solutions

### ❌ Issue 1: "INTERNAL_ERROR" when creating expense

**Problem:** The API returns internal error when you try to create an expense.

**Solution:** This was caused by missing authentication. I've fixed it!

**How to test:**
```bash
# Make sure server is running
python src/app.py

# In a new terminal, test the API:
curl -X POST http://localhost:5000/api/v1/expenses ^
  -H "Content-Type: application/json" ^
  -d "{\"group_id\":\"group123\",\"description\":\"Dinner\",\"amount\":1200.00,\"split_type\":\"equal\",\"split_among\":[\"user1\",\"user2\",\"user3\",\"user4\"],\"payers\":[{\"user_id\":\"user1\",\"amount\":1200.00}],\"created_by\":\"user1\"}"
```

**Expected Response:**
```json
{
  "id": "507f1f77bcf86cd799439020",
  "group_id": "group123",
  "description": "Dinner",
  "amount": 1200.0,
  "splits": [
    {"user_id": "user1", "amount": 300.0, "percentage": 25.0},
    {"user_id": "user2", "amount": 300.0, "percentage": 25.0},
    {"user_id": "user3", "amount": 300.0, "percentage": 25.0},
    {"user_id": "user4", "amount": 300.0, "percentage": 25.0}
  ],
  "created_at": "2024-01-21T10:00:00Z"
}
```

---

### ❌ Issue 2: "ModuleNotFoundError: No module named 'flask'"

**Problem:** Python can't find Flask or other dependencies.

**Solution:**
```bash
# Make sure virtual environment is activated
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

---

### ❌ Issue 3: "Address already in use" or Port 5000 busy

**Problem:** Another application is using port 5000.

**Solution 1 - Kill the process:**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F
```

**Solution 2 - Use different port:**
```python
# In src/app.py, change the last line to:
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)  # Changed to 5001
```

---

### ❌ Issue 4: Tests failing with import errors

**Problem:** Tests can't import modules from src.

**Solution:**
```bash
# Make sure you're in project root
cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill

# Set PYTHONPATH (Windows)
set PYTHONPATH=%CD%

# Run tests
pytest tests/ -v
```

---

### ❌ Issue 5: "Connection refused" when testing API

**Problem:** Server is not running.

**Solution:**
```bash
# Terminal 1: Start the server
cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill
venv\Scripts\activate
python src/app.py

# Wait for: "Running on http://127.0.0.1:5000"

# Terminal 2: Test the API
curl http://localhost:5000/api/v1/health
```

---

### ❌ Issue 6: Git push rejected

**Problem:** GitHub repository doesn't exist or wrong URL.

**Solution:**
```bash
# 1. Create repository on GitHub first
# Go to https://github.com/rathodkiran02
# Click "New" and create "phonepe-split-bill"

# 2. Check remote URL
git remote -v

# 3. If wrong, remove and re-add
git remote remove origin
git remote add origin https://github.com/rathodkiran02/phonepe-split-bill.git

# 4. Push again
git push -u origin main
```

---

## ✅ Quick Test Commands

### Test 1: Health Check
```bash
curl http://localhost:5000/api/v1/health
```

### Test 2: Create Equal Split Expense
```bash
curl -X POST http://localhost:5000/api/v1/expenses ^
  -H "Content-Type: application/json" ^
  -d "{\"group_id\":\"group123\",\"description\":\"Dinner\",\"amount\":1200.00,\"split_type\":\"equal\",\"split_among\":[\"user1\",\"user2\",\"user3\",\"user4\"],\"payers\":[{\"user_id\":\"user1\",\"amount\":1200.00}],\"created_by\":\"user1\"}"
```

### Test 3: Create Unequal Split
```bash
curl -X POST http://localhost:5000/api/v1/expenses ^
  -H "Content-Type: application/json" ^
  -d "{\"group_id\":\"group123\",\"description\":\"Groceries\",\"amount\":2000.00,\"split_type\":\"unequal\",\"splits\":[{\"user_id\":\"user1\",\"amount\":800.00},{\"user_id\":\"user2\",\"amount\":1200.00}],\"payers\":[{\"user_id\":\"user1\",\"amount\":2000.00}],\"created_by\":\"user1\"}"
```

### Test 4: Get Optimized Settlement
```bash
curl http://localhost:5000/api/v1/settlements/optimize/group123
```

### Test 5: Get Expenses
```bash
curl http://localhost:5000/api/v1/expenses?group_id=group123
```

---

## 🐍 Using Python Test Script (Easier!)

Instead of curl commands, use the Python test script:

```bash
# Make sure server is running in another terminal
python src/app.py

# In new terminal, run test script
python test_api.py
```

This will test all endpoints automatically and show you the results!

---

## 🔍 Debugging Tips

### Enable Debug Mode
```python
# In src/app.py, debug is already enabled:
app.run(host='0.0.0.0', port=5000, debug=True)
```

### Check Logs
The server prints all requests and errors to the console. Look for:
- Request method and path
- Status code
- Error messages

### Test Individual Components
```python
# Test split calculator directly
python

>>> from src.services.split_calculator import SplitCalculator
>>> calc = SplitCalculator()
>>> calc.calculate_equal_split(1200, ['user1', 'user2', 'user3', 'user4'])
[{'user_id': 'user1', 'amount': 300.0, 'percentage': 25.0}, ...]
```

---

## 📞 Still Having Issues?

### Check These:
1. ✅ Python version 3.9+ installed?
   ```bash
   python --version
   ```

2. ✅ Virtual environment activated?
   ```bash
   # You should see (venv) in your prompt
   ```

3. ✅ Dependencies installed?
   ```bash
   pip list | findstr Flask
   ```

4. ✅ In correct directory?
   ```bash
   cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill
   ```

5. ✅ Server running?
   ```bash
   # Should see: "Running on http://127.0.0.1:5000"
   ```

---

## 🎯 Next Steps After Fixing

1. ✅ Run the Python test script: `python test_api.py`
2. ✅ Run unit tests: `pytest tests/ -v`
3. ✅ Push to GitHub (see README.md)
4. ✅ Start learning the code (see QUICKSTART.md)

---

**The error is now fixed! Try the test commands above.** 🚀
