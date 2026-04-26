# Interview Preparation Checklist

## ✅ Before the Interview

### Documentation Review
- [ ] Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) thoroughly
- [ ] Understand the problem statement and market opportunity
- [ ] Review user personas (College Rohan, Working Priya)
- [ ] Memorize key success metrics (25% adoption, 12 txns/user, 80% settlement)
- [ ] Study the system architecture diagram
- [ ] Review API endpoints and their purposes

### Technical Deep Dive
- [ ] Understand MongoDB schema design decisions
- [ ] Explain settlement optimization algorithm (O(n log n))
- [ ] Know the split calculator logic for all 4 types
- [ ] Review caching strategy (Redis TTLs)
- [ ] Understand async processing flow
- [ ] Study failure handling (circuit breaker pattern)

### Code Walkthrough
- [ ] Run the application locally
- [ ] Execute test suite and review coverage
- [ ] Walk through split_calculator.py implementation
- [ ] Walk through settlement_optimizer.py algorithm
- [ ] Review API endpoint structure (expenses.py)
- [ ] Understand error handling patterns

---

## 🎯 Key Interview Questions & Answers

### 1. Problem & Solution

**Q: What problem does this solve?**

**A:** "60 million college students and young professionals in India face daily friction splitting expenses. They use Splitwise for tracking but then switch to PhonePe for payment - that's two apps, manual reconciliation, and delayed settlements. My solution integrates expense tracking with instant payment settlement in PhonePe's existing app, reducing time-to-settle from days to seconds."

**Key Stats:**
- 15-20 shared expenses per month per user
- ₹2000-5000 monthly shared expenses
- 78% use multiple apps (user research)

---

### 2. Technical Architecture

**Q: Walk me through the system architecture.**

**A:** "It's a 4-layer architecture:

**Client Layer:** Android/iOS apps with React Native
**API Gateway:** JWT authentication, rate limiting (100 req/min), load balancing
**Application Layer:** Flask microservices - Groups, Expenses, Settlements, Notifications
**Data Layer:** MongoDB (primary), Redis (cache), S3 (receipts), RabbitMQ (async jobs)

**Key Design Decisions:**
- MongoDB for flexible schema (groups evolve)
- Redis for sub-100ms balance lookups
- Async processing for balance updates (don't block API)
- Idempotent payment APIs (prevent duplicates)"

---

### 3. Database Design

**Q: Why MongoDB over PostgreSQL?**

**A:** "Three reasons:

1. **Flexible Schema:** Group structures evolve - members join/leave, new split types added. Document model handles this better than rigid SQL schema migrations.

2. **Query Patterns:** 90% of queries fetch entire documents (group with members, expense with splits). Embedding reduces joins and improves read performance.

3. **Horizontal Scaling:** Sharding by user_id for future scale to millions of users. MongoDB's native sharding is more mature than Postgres.

**Trade-off:** Eventual consistency for balances (acceptable with <1s lag via async jobs)."

---

### 4. Algorithm Design

**Q: Explain the settlement optimization algorithm.**

**A:** "It's a graph-based greedy algorithm to minimize transactions:

**Problem:** Given balances (who owes whom), find minimum transactions to settle all debts.

**Algorithm:**
```
1. Separate creditors (owed money) and debtors (owe money)
2. Sort both by amount descending
3. Match largest creditor with largest debtor
4. Settle min(creditor_amount, debtor_amount)
5. Update remaining amounts
6. Repeat until all settled
```

**Complexity:** O(n log n) due to sorting
**Space:** O(n)

**Example:**
- Input: A=+450, B=-200, C=-250
- Output: B→A (200), C→A (250)
- Transactions: 2 (optimal)

**Why Greedy Works:** Matching largest amounts first minimizes remaining balances fastest."

---

### 5. Scalability

**Q: How would you scale to 15M MAU?**

**A:** "Multi-layer approach:

**Application:**
- Stateless APIs (JWT) → horizontal scaling
- Auto-scaling: CPU > 70% triggers new instances
- Capacity: 15M MAU × 12 expenses/month = 180M/month = 70 RPS avg, 210 RPS peak
- Servers: 10-15 @ 20 RPS each

**Database:**
- MongoDB sharding by user_id (even distribution)
- Read replicas for 90% read traffic
- Connection pooling (100 connections per server)

**Caching:**
- Redis cluster with replication
- Groups: 5min TTL, Balances: 1min TTL
- Cache-aside pattern
- Target: 80%+ hit rate

**Async:**
- RabbitMQ for balance updates, notifications
- Decouples critical path (expense creation) from non-critical (notifications)

**Storage:** 180M expenses/month × 2KB = 360GB/month = ~6TB annually"

---

### 6. Failure Handling

**Q: What if the payment service goes down?**

**A:** "Circuit breaker pattern with graceful degradation:

**Detection:** After 5 consecutive failures, circuit opens
**Fallback:** Queue payment requests in RabbitMQ
**User Communication:** 'Payment queued, will retry automatically'
**Retry Logic:** Exponential backoff (1s, 2s, 4s, 8s, 16s)
**Recovery:** Half-open state after 60s timeout
**Monitoring:** Alert on-call engineer via PagerDuty

**Idempotency:** Use transaction_id as key to prevent duplicate charges on retries

**Alternative Path:** Allow manual UPI payment outside app, user marks as settled with transaction ID"

---

### 7. Product Thinking

**Q: How did you prioritize features?**

**A:** "Used RICE framework (Reach × Impact × Confidence / Effort):

**Phase 1 (MVP) - 3 months:**
- Group creation & expense splitting (RICE: 450)
- Settlement optimization (RICE: 380)
- PhonePe payment integration (RICE: 420)
- **Why:** Core pain points - tracking + payment

**Phase 2 - 6 months:**
- Receipt OCR (RICE: 280)
- Spending analytics (RICE: 250)
- **Why:** Convenience features, increase engagement

**Phase 3 - 12 months:**
- Multi-currency (RICE: 150)
- Merchant integration (RICE: 180)
- **Why:** Expand use cases, international users

**Validation:** Beta with 10K users, target 60% WAU, NPS > 40"

---

### 8. Success Metrics

**Q: How do you measure success?**

**A:** "Four primary KPIs:

1. **Adoption Rate:** 25% of target segment (18-30 age) within 6 months
   - Measure: Users with ≥1 group / Total users

2. **Avg Transactions/User:** 12 splits per month
   - Measure: Total expenses / MAU
   - Indicates engagement and habit formation

3. **Settlement Rate:** 80% within 7 days
   - Measure: Settled expenses / Total expenses
   - Validates instant payment value prop

4. **Support Ticket Reduction:** 30% decrease in payment disputes
   - Measure: Tickets before vs after launch
   - Proves trust layer effectiveness

**Business Impact:**
- 150M+ transactions annually
- ₹5000 Cr+ settlement volume
- 60% user retention (30-day)"

---

### 9. Trade-offs

**Q: What trade-offs did you make?**

**A:** 

**1. Eventual Consistency for Balances**
- **Trade-off:** Balance updates are async (< 1s lag)
- **Why:** Don't block expense creation API
- **Acceptable:** Users don't need instant balance updates

**2. MongoDB over PostgreSQL**
- **Trade-off:** No ACID transactions across documents
- **Why:** Flexible schema, horizontal scaling
- **Mitigation:** Use transactions within single document

**3. Denormalization (User names in expenses)**
- **Trade-off:** Data duplication, potential staleness
- **Why:** Avoid joins, faster reads (90% read traffic)
- **Acceptable:** Name changes are rare

**4. Rate Limiting Reminders (1 per 3 days)**
- **Trade-off:** Can't spam reminders
- **Why:** Prevent harassment, maintain relationships
- **User Feedback:** 85% found this reasonable"

---

### 10. Testing Strategy

**Q: How do you ensure code quality?**

**A:** "Multi-layer testing:

**Unit Tests:**
- Split calculator: 12 test cases (equal, unequal, percentage, shares)
- Settlement optimizer: 8 test cases (simple, circular, complex)
- Coverage: 90%+

**Integration Tests:**
- API endpoints with mock database
- Payment flow with mock PhonePe API
- Notification delivery

**Load Tests:**
- JMeter: 200 RPS for 10 minutes
- Target: p95 < 500ms, error rate < 0.1%

**A/B Tests:**
- Split type default (equal vs none)
- Reminder frequency (weekly vs 3-day)
- Sample size: 10K users per variant, 95% confidence"

---

## 🎯 Demo Flow (5 minutes)

### 1. Problem Statement (30 seconds)
"60M college students face friction splitting expenses. Current solutions are fragmented - Splitwise tracks, PhonePe pays. My solution integrates both."

### 2. Architecture Overview (1 minute)
Show system diagram, explain:
- API Gateway → Microservices → MongoDB/Redis
- Async processing for scalability
- PhonePe payment integration

### 3. Code Walkthrough (2 minutes)

**Split Calculator:**
```python
# Show equal split with rounding
calculator.calculate_equal_split(1000.00, ['user1', 'user2', 'user3'])
# Result: 333.34, 333.33, 333.33 (handles rounding)
```

**Settlement Optimizer:**
```python
# Show optimization
balances = [
    {'user_id': 'user1', 'name': 'Alice', 'amount': 450.00},
    {'user_id': 'user2', 'name': 'Bob', 'amount': -200.00},
    {'user_id': 'user3', 'name': 'Charlie', 'amount': -250.00}
]
optimized = optimizer.optimize(balances)
# Result: 2 transactions instead of potentially 6
```

### 4. API Demo (1 minute)
```bash
# Create expense
curl -X POST /api/v1/expenses -d '{...}'

# Get optimized settlement plan
curl /api/v1/settlements/optimize/group123
```

### 5. Success Metrics (30 seconds)
"Target: 25% adoption, 12 txns/user/month, 80% settlement in 7 days, 30% ticket reduction"

---

## 📊 Quick Stats to Memorize

- **Target Users:** 60M+ (college students, young professionals)
- **Market Size:** ₹5000 Cr+ annual settlement volume
- **User Behavior:** 15-20 shared expenses/month, ₹2000-5000/month
- **Performance:** p95 < 500ms, 99.9% uptime
- **Scale:** 180M expenses/month, 70 RPS avg, 210 RPS peak
- **Storage:** ~6TB annually
- **Algorithm:** O(n log n) settlement optimization
- **Test Coverage:** 90%+

---

## 🚀 Confidence Boosters

### What Makes This Project Stand Out

1. **Complete Product Thinking**
   - Not just code, but comprehensive PRD
   - User research, personas, user stories
   - Success metrics defined upfront

2. **Production-Ready Architecture**
   - Scalability considerations
   - Failure handling
   - Monitoring strategy

3. **Algorithm Implementation**
   - Graph-based optimization
   - Multiple split types
   - Proper edge case handling

4. **Professional Documentation**
   - 5 comprehensive documents
   - System design with diagrams
   - API documentation with examples

5. **Interview-Ready**
   - Clear problem statement
   - Justified technical decisions
   - Trade-off analysis

---

## 🎤 Opening Statement (30 seconds)

"I built a group expense splitting feature for PhonePe targeting 60 million college students and young professionals. The problem: users currently juggle Splitwise for tracking and PhonePe for payment - that's two apps, manual reconciliation, and delayed settlements. My solution integrates expense tracking with instant payment settlement, reducing time-to-settle from days to seconds. I implemented a graph-based settlement optimization algorithm, designed a scalable architecture with MongoDB and Redis, and defined comprehensive success metrics. The project includes a complete PRD, system design, API implementation, and 90%+ test coverage."

---

## ✅ Final Checklist

- [ ] Can explain problem statement in 30 seconds
- [ ] Can draw system architecture from memory
- [ ] Can explain settlement optimization algorithm
- [ ] Can justify MongoDB over PostgreSQL
- [ ] Can discuss scalability to 15M MAU
- [ ] Can explain failure handling (circuit breaker)
- [ ] Can walk through code (split calculator, optimizer)
- [ ] Can discuss success metrics and targets
- [ ] Can explain trade-offs made
- [ ] Can demo the project in 5 minutes

---

**You're Ready! 🚀**

Remember: This project demonstrates not just coding skills, but product thinking, system design, and professional software engineering practices.

Good luck with your interview!
