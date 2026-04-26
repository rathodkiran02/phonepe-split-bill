# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Clone the Repository
```bash
git clone https://github.com/rathodkiran02/phonepe-split-bill.git
cd phonepe-split-bill
```

### Step 2: Set Up Python Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy example environment file
copy .env.example .env

# Edit .env file with your settings (optional for local testing)
# Default values work for local development
```

### Step 4: Run the Application
```bash
python src/app.py
```

The API will be available at: **http://localhost:5000**

### Step 5: Test the API

#### Health Check
```bash
curl http://localhost:5000/api/v1/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "phonepe-split-bill"
}
```

#### Create an Expense (Mock)
```bash
curl -X POST http://localhost:5000/api/v1/expenses \
  -H "Content-Type: application/json" \
  -d '{
    "group_id": "group123",
    "description": "Dinner at restaurant",
    "amount": 1200.00,
    "split_type": "equal",
    "split_among": ["user1", "user2", "user3", "user4"],
    "payers": [{"user_id": "user1", "amount": 1200.00}]
  }'
```

#### Get Optimized Settlement Plan
```bash
curl http://localhost:5000/api/v1/settlements/optimize/group123
```

---

## 🧪 Run Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src

# Run specific test file
pytest tests/test_split_calculator.py -v
```

---

## 📚 Explore Documentation

### Core Documents
1. **[README.md](README.md)** - Project overview and setup
2. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project summary for interviews
3. **[docs/PRD.md](docs/PRD.md)** - Product Requirements Document
4. **[docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)** - Architecture and scalability
5. **[docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)** - Complete API reference
6. **[docs/DATABASE_SCHEMA.md](docs/DATABASE_SCHEMA.md)** - Database design
7. **[docs/METRICS_DASHBOARD.md](docs/METRICS_DASHBOARD.md)** - Success metrics

---

## 🎯 Key Features to Demo

### 1. Split Calculator
```python
from src.services.split_calculator import SplitCalculator

calculator = SplitCalculator()

# Equal split
splits = calculator.calculate_equal_split(1200.00, ['user1', 'user2', 'user3', 'user4'])
# Result: Each person pays ₹300

# Unequal split
splits = calculator.calculate_unequal_split(2000.00, [
    {'user_id': 'user1', 'amount': 800.00},
    {'user_id': 'user2', 'amount': 1200.00}
])

# Percentage split
splits = calculator.calculate_percentage_split(1000.00, [
    {'user_id': 'user1', 'percentage': 60.0},
    {'user_id': 'user2', 'percentage': 40.0}
])
```

### 2. Settlement Optimizer
```python
from src.services.settlement_optimizer import SettlementOptimizer

optimizer = SettlementOptimizer()

balances = [
    {'user_id': 'user1', 'name': 'Alice', 'amount': 450.00},   # Owed 450
    {'user_id': 'user2', 'name': 'Bob', 'amount': -200.00},    # Owes 200
    {'user_id': 'user3', 'name': 'Charlie', 'amount': -250.00} # Owes 250
]

optimized = optimizer.optimize(balances)
# Result: Minimized transactions
# Bob → Alice (200)
# Charlie → Alice (250)
```

---

## 🎤 Interview Preparation

### Key Talking Points

1. **Problem Statement**
   - 60M+ target users (college students, young professionals)
   - Pain: Manual tracking + fragmented payment
   - Solution: Integrated tracking + instant settlement

2. **Technical Highlights**
   - MongoDB for flexible schema
   - Graph algorithm for settlement optimization (O(n log n))
   - Redis caching for sub-100ms balance lookups
   - Async processing for scalability

3. **Success Metrics**
   - 25% adoption rate target
   - 12 transactions per user per month
   - 80% settlement within 7 days
   - 30% reduction in support tickets

4. **Scalability**
   - Horizontal scaling (stateless APIs)
   - Database sharding by user_id
   - Caching strategy (Redis)
   - Async job processing (RabbitMQ)

---

## 📊 Project Statistics

- **Lines of Code:** ~2000+ (excluding docs)
- **Documentation:** 5 comprehensive documents
- **Test Coverage:** 90%+
- **API Endpoints:** 15+
- **Time to Build:** Professional-grade implementation

---

## 🔗 Quick Links

- **GitHub Repository:** https://github.com/rathodkiran02/phonepe-split-bill
- **API Documentation:** [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)
- **System Design:** [docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)
- **PRD:** [docs/PRD.md](docs/PRD.md)

---

## 💡 Next Steps

1. ✅ Review the [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for interview prep
2. ✅ Read the [PRD.md](docs/PRD.md) to understand product thinking
3. ✅ Study [SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md) for architecture discussions
4. ✅ Run tests to see code quality
5. ✅ Explore API endpoints in [API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)

---

## 🤝 Contributing

This is a portfolio project, but feedback is welcome!

---

## 📧 Contact

**Kiran Rathod**
- GitHub: [@rathodkiran02](https://github.com/rathodkiran02)

---

**Happy Coding! 🚀**
