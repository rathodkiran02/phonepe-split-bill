# 🚀 START HERE - Simple Guide

## ✅ I Fixed Your Error!

The "INTERNAL_ERROR" is now fixed. Follow these steps:

---

## Step 1: Test the API (5 minutes)

### Open Terminal 1 - Start Server
```bash
cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill
venv\Scripts\activate
python src/app.py
```

**Wait for:** `Running on http://127.0.0.1:5000`

### Open Terminal 2 - Test API
```bash
cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill
venv\Scripts\activate
python test_api.py
```

**You should see:** ✅ All tests passed!

---

## Step 2: Try Manual Tests (5 minutes)

Keep server running, open Terminal 3:

### Test 1: Health Check
```bash
curl http://localhost:5000/api/v1/health
```

**Expected:**
```json
{"status": "healthy", "service": "phonepe-split-bill"}
```

### Test 2: Create Expense (Equal Split)
```bash
curl -X POST http://localhost:5000/api/v1/expenses -H "Content-Type: application/json" -d "{\"group_id\":\"group123\",\"description\":\"Dinner\",\"amount\":1200.00,\"split_type\":\"equal\",\"split_among\":[\"user1\",\"user2\",\"user3\",\"user4\"],\"payers\":[{\"user_id\":\"user1\",\"amount\":1200.00}],\"created_by\":\"user1\"}"
```

**Expected:** Each person pays ₹300

### Test 3: Optimized Settlement
```bash
curl http://localhost:5000/api/v1/settlements/optimize/group123
```

**Expected:** Shows optimized payment plan

---

## Step 3: Run Unit Tests (2 minutes)

```bash
pytest tests/ -v
```

**Expected:** All tests pass ✅

---

## Step 4: Push to GitHub (5 minutes)

### Create Repository on GitHub
1. Go to https://github.com/rathodkiran02
2. Click "New" button
3. Name: `phonepe-split-bill`
4. Click "Create repository"

### Push Code
```bash
cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill
git init
git add .
git commit -m "PhonePe Split Bill - Complete Implementation"
git branch -M main
git remote add origin https://github.com/rathodkiran02/phonepe-split-bill.git
git push -u origin main
```

**Done!** Your project is now on GitHub! 🎉

---

## Step 5: Learn the Code (This Week)

### Day 1: Understand Split Calculator
```bash
# Open this file and read it
code src/services/split_calculator.py
```

**What it does:**
- Equal split: 1200 ÷ 4 = 300 each
- Unequal split: Custom amounts
- Percentage split: 60-40 split
- Share split: 2:1:1 ratio

**Try it:**
```python
python

>>> from src.services.split_calculator import SplitCalculator
>>> calc = SplitCalculator()
>>> calc.calculate_equal_split(1200, ['A', 'B', 'C', 'D'])
```

### Day 2: Understand Settlement Optimizer
```bash
code src/services/settlement_optimizer.py
```

**What it does:**
- Minimizes number of transactions
- Example: 6 transactions → 3 optimized

**Try it:**
```python
>>> from src.services.settlement_optimizer import SettlementOptimizer
>>> opt = SettlementOptimizer()
>>> balances = [
...     {'user_id': 'A', 'name': 'Alice', 'amount': 450},
...     {'user_id': 'B', 'name': 'Bob', 'amount': -200},
...     {'user_id': 'C', 'name': 'Charlie', 'amount': -250}
... ]
>>> opt.optimize(balances)
```

### Day 3: Understand API Structure
```bash
code src/api/expenses.py
```

**What it does:**
- Validates requests
- Calls split calculator
- Returns formatted response

### Day 4-5: Read Documentation
- `docs/PRD.md` - Understand the problem
- `docs/SYSTEM_DESIGN.md` - Understand architecture
- `PROJECT_SUMMARY.md` - Complete overview

### Day 6-7: Practice Interview
- Read `INTERVIEW_PREP.md`
- Practice 5-minute demo
- Memorize key points

---

## 🎯 Quick Reference

### Start Server
```bash
cd c:\Users\rkira\OneDrive\Desktop\joveo\phonepe-split-bill
venv\Scripts\activate
python src/app.py
```

### Run Tests
```bash
pytest tests/ -v
```

### Test API
```bash
python test_api.py
```

### Stop Server
Press `Ctrl + C` in the terminal

---

## 📚 Important Files

| File | What It Does |
|------|--------------|
| `src/app.py` | Main application |
| `src/services/split_calculator.py` | Split logic |
| `src/services/settlement_optimizer.py` | Optimization algorithm |
| `src/api/expenses.py` | API endpoints |
| `test_api.py` | Test all endpoints |
| `tests/` | Unit tests |
| `docs/PRD.md` | Product requirements |
| `INTERVIEW_PREP.md` | Interview Q&A |

---

## 🎤 Interview Prep (30 seconds)

**Problem:** 60M college students face friction splitting expenses. Current solutions are fragmented.

**Solution:** Integrated tracking + instant payment in PhonePe.

**Tech:** Flask, MongoDB, Redis. Graph algorithm for optimization (O(n log n)).

**Metrics:** 25% adoption, 12 txns/user/month, 80% settlement in 7 days.

---

## ❓ Having Issues?

See `TROUBLESHOOTING.md` for solutions to common problems.

---

## ✅ Your Checklist

- [ ] Server runs successfully
- [ ] All API tests pass
- [ ] Unit tests pass
- [ ] Code pushed to GitHub
- [ ] Read split_calculator.py
- [ ] Read settlement_optimizer.py
- [ ] Read PRD.md
- [ ] Practice interview demo

---

**You're all set! Start with Step 1 above.** 🚀

**Questions? Check TROUBLESHOOTING.md or QUICKSTART.md**
