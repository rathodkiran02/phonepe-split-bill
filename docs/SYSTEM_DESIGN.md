# System Design Document

## PhonePe Split Bill Feature

**Version:** 1.0  
**Author:** Kiran Rathod  
**Last Updated:** January 2025

---

## Table of Contents
1. [High-Level Architecture](#high-level-architecture)
2. [Component Design](#component-design)
3. [Data Flow](#data-flow)
4. [Scalability Strategy](#scalability-strategy)
5. [Security Design](#security-design)
6. [Performance Optimization](#performance-optimization)
7. [Failure Handling](#failure-handling)

---

## 1. High-Level Architecture

### 1.1 System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        Client Layer                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Android    │  │     iOS      │  │     Web      │      │
│  │     App      │  │     App      │  │   (Future)   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ HTTPS/REST
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                       │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  - Authentication (JWT)                                 │ │
│  │  - Rate Limiting                                        │ │
│  │  - Request Validation                                   │ │
│  │  - Load Balancing                                       │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Groups  │  │ Expenses │  │Settlement│  │   Auth   │   │
│  │ Service  │  │ Service  │  │ Service  │  │ Service  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      Data Layer                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │ MongoDB  │  │  Redis   │  │   S3     │  │  Queue   │   │
│  │(Primary) │  │ (Cache)  │  │(Storage) │  │ (Jobs)   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   External Services                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                  │
│  │ PhonePe  │  │   FCM    │  │   SMS    │                  │
│  │ Payment  │  │  (Push)  │  │ Gateway  │                  │
│  └──────────┘  └──────────┘  └──────────┘                  │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 Technology Stack

| Layer | Technology | Justification |
|-------|-----------|---------------|
| **API** | Flask (Python) | Lightweight, fast development, good for MVP |
| **Database** | MongoDB | Flexible schema, horizontal scaling, document model fits use case |
| **Cache** | Redis | Fast in-memory cache, pub/sub for real-time updates |
| **Storage** | AWS S3 | Scalable object storage for receipts |
| **Queue** | RabbitMQ | Async job processing (notifications, balance updates) |
| **Auth** | JWT | Stateless, scalable authentication |
| **Deployment** | Docker + K8s | Containerization, orchestration, auto-scaling |

---

## 2. Component Design

### 2.1 Groups Service

**Responsibilities:**
- Create/update/delete groups
- Manage group members
- Group permissions and roles

**Key APIs:**
- `POST /groups` - Create group
- `GET /groups/{id}` - Get group details
- `POST /groups/{id}/members` - Add member

**Design Decisions:**
- Embed member list in group document (fast reads)
- Soft delete for data integrity
- Admin role for group management

### 2.2 Expenses Service

**Responsibilities:**
- Create/update/delete expenses
- Calculate splits (equal, unequal, percentage)
- Attach receipts
- Expense history and filtering

**Key APIs:**
- `POST /expenses` - Create expense
- `GET /expenses` - List expenses
- `PUT /expenses/{id}` - Update expense

**Design Decisions:**
- Immutable expense records (edit creates audit trail)
- Splits embedded in expense document
- Async balance recalculation

**Split Calculation Algorithm:**
```python
def calculate_equal_split(amount, members):
    per_person = amount / len(members)
    # Handle rounding: first person gets difference
    splits = []
    for i, member in enumerate(members):
        split = per_person
        if i == 0:
            split += (amount - per_person * len(members))
        splits.append({'user': member, 'amount': round(split, 2)})
    return splits
```

### 2.3 Settlement Service

**Responsibilities:**
- Calculate balances
- Optimize settlement plan (minimize transactions)
- Record settlements
- Integrate with PhonePe payment

**Key APIs:**
- `GET /groups/{id}/balances` - Get balances
- `GET /settlements/optimize/{groupId}` - Optimized plan
- `POST /settlements` - Record settlement

**Settlement Optimization Algorithm:**
```
Input: List of balances (positive = owed, negative = owes)
Output: Minimum transactions to settle all debts

Algorithm:
1. Separate creditors and debtors
2. Sort both by amount (descending)
3. Match largest creditor with largest debtor
4. Settle min(creditor_amount, debtor_amount)
5. Update remaining amounts
6. Repeat until all settled

Time Complexity: O(n log n)
Space Complexity: O(n)

Example:
Balances: A=+300, B=-200, C=-100
Optimized: B→A (200), C→A (100)
Transactions: 2 (instead of potentially more)
```

### 2.4 Notification Service

**Responsibilities:**
- Send push notifications (FCM)
- Send SMS reminders
- In-app notifications
- Notification preferences

**Event Types:**
- Expense added
- Payment received
- Reminder sent
- Member added/removed

**Design:**
- Async processing via message queue
- Retry mechanism for failed deliveries
- Rate limiting on reminders (1 per 3 days)

---

## 3. Data Flow

### 3.1 Add Expense Flow

```
User → API Gateway → Expenses Service
                          ↓
                    Validate Request
                          ↓
                    Calculate Splits
                          ↓
                    Save to MongoDB
                          ↓
                    Publish Event
                          ↓
        ┌─────────────────┴─────────────────┐
        ▼                                    ▼
  Update Balances                    Send Notifications
  (Async Job)                        (Async Job)
        ↓                                    ↓
  Update Cache                         FCM/SMS
```

**Steps:**
1. User submits expense via mobile app
2. API Gateway validates JWT token
3. Expenses Service validates request
4. Split Calculator computes individual shares
5. Expense saved to MongoDB
6. Event published to message queue
7. Background job updates balances
8. Notification service sends push notifications
9. Cache updated for fast reads

**Latency:** < 200ms (synchronous part)

### 3.2 Settlement Flow

```
User → Tap "Pay Now" → Settlement Service
                              ↓
                        Get Balance
                              ↓
                        Initiate PhonePe Payment
                              ↓
                        PhonePe UPI Flow
                              ↓
                        Payment Callback
                              ↓
                        Record Settlement
                              ↓
                        Update Balances
                              ↓
                        Notify Recipient
```

**Idempotency:**
- Use transaction_id as idempotency key
- Prevent duplicate settlements
- Handle payment retries gracefully

---

## 4. Scalability Strategy

### 4.1 Horizontal Scaling

**API Servers:**
- Stateless design (JWT auth)
- Load balancer distributes traffic
- Auto-scaling based on CPU/memory

**Database:**
- MongoDB sharding by user_id
- Read replicas for read-heavy operations
- Connection pooling

**Cache:**
- Redis cluster with replication
- Cache-aside pattern
- TTL-based invalidation

### 4.2 Capacity Planning

**Assumptions:**
- 15M MAU (Monthly Active Users)
- 12 expenses per user per month
- 180M expenses per month = 6M per day

**Storage:**
- Expense: ~2KB per document
- 180M expenses/month = 360GB/month
- With indexes and overhead: ~500GB/month
- Annual: ~6TB

**Compute:**
- 6M requests/day = 70 requests/second (avg)
- Peak (3x): 210 requests/second
- Servers needed: 10-15 (assuming 20 RPS per server)

### 4.3 Caching Strategy

| Data | TTL | Invalidation |
|------|-----|--------------|
| Group details | 5 min | On update |
| User balances | 1 min | On expense/settlement |
| Recent expenses | 2 min | On new expense |
| User profile | 10 min | On update |

---

## 5. Security Design

### 5.1 Authentication & Authorization

**JWT Token Structure:**
```json
{
  "user_id": "507f1f77bcf86cd799439011",
  "phonepe_id": "rohan@phonepe",
  "exp": 1642857600,
  "iat": 1642771200
}
```

**Authorization Levels:**
- **Public**: Register, Login
- **Authenticated**: View own groups, expenses
- **Group Member**: View group details, add expenses
- **Group Admin**: Manage members, delete group

### 5.2 Data Security

**Encryption:**
- TLS 1.3 for data in transit
- AES-256 for sensitive data at rest
- Payment data: PCI-DSS compliant

**Input Validation:**
- Sanitize all user inputs
- Parameterized queries (prevent injection)
- File upload validation (type, size)

**Rate Limiting:**
- 100 requests/minute per user (general)
- 10 requests/minute for payment endpoints
- 1 reminder per 3 days per user

### 5.3 Privacy

**Data Access:**
- Users can only access their groups
- Group members can only see group expenses
- Soft delete preserves audit trail

**Compliance:**
- GDPR: Right to deletion, data export
- PCI-DSS: Payment data handling
- Data retention: 7 years for financial records

---

## 6. Performance Optimization

### 6.1 Database Optimization

**Indexes:**
```javascript
// Groups
db.groups.createIndex({ "members.user_id": 1 })
db.groups.createIndex({ created_by: 1 })

// Expenses
db.expenses.createIndex({ group_id: 1, date: -1 })
db.expenses.createIndex({ "splits.user_id": 1 })

// Balances
db.balances.createIndex({ group_id: 1, user_id: 1 }, { unique: true })
```

**Query Optimization:**
- Use projection to fetch only needed fields
- Limit result sets with pagination
- Aggregate pipelines for complex queries

### 6.2 API Optimization

**Response Time Targets:**
- p50: < 100ms
- p95: < 500ms
- p99: < 1000ms

**Techniques:**
- Async processing for non-critical operations
- Batch database operations
- Connection pooling
- Gzip compression

### 6.3 Caching Patterns

**Cache-Aside:**
```python
def get_group(group_id):
    # Try cache first
    cached = redis.get(f"group:{group_id}")
    if cached:
        return cached
    
    # Cache miss: fetch from DB
    group = db.groups.find_one({"_id": group_id})
    
    # Update cache
    redis.setex(f"group:{group_id}", 300, group)
    return group
```

---

## 7. Failure Handling

### 7.1 Failure Scenarios

| Scenario | Impact | Mitigation |
|----------|--------|------------|
| **Database Down** | High | Read replicas, circuit breaker, graceful degradation |
| **Payment Service Down** | High | Queue payments, retry mechanism, user notification |
| **Cache Down** | Medium | Fallback to database, performance degradation |
| **Notification Failure** | Low | Retry queue, eventual delivery |

### 7.2 Circuit Breaker Pattern

```python
class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout=60):
        self.failure_count = 0
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    def call(self, func):
        if self.state == "OPEN":
            if time.time() - self.last_failure > self.timeout:
                self.state = "HALF_OPEN"
            else:
                raise Exception("Circuit breaker is OPEN")
        
        try:
            result = func()
            if self.state == "HALF_OPEN":
                self.state = "CLOSED"
                self.failure_count = 0
            return result
        except Exception as e:
            self.failure_count += 1
            if self.failure_count >= self.failure_threshold:
                self.state = "OPEN"
                self.last_failure = time.time()
            raise e
```

### 7.3 Disaster Recovery

**Backup Strategy:**
- Automated daily backups
- Point-in-time recovery (48 hours)
- Cross-region replication

**Recovery Objectives:**
- RPO (Recovery Point Objective): < 1 hour
- RTO (Recovery Time Objective): < 4 hours

**Runbook:**
1. Detect failure (monitoring alerts)
2. Assess impact and scope
3. Switch to backup region (if needed)
4. Restore from latest backup
5. Verify data integrity
6. Resume normal operations
7. Post-mortem analysis

---

## 8. Monitoring & Observability

### 8.1 Key Metrics

**Application Metrics:**
- Request rate (requests/second)
- Error rate (%)
- Response time (p50, p95, p99)
- Active users (DAU, MAU)

**Business Metrics:**
- Expenses created per day
- Settlements completed per day
- Average settlement time
- User retention rate

**Infrastructure Metrics:**
- CPU utilization
- Memory usage
- Disk I/O
- Network throughput

### 8.2 Logging

**Log Levels:**
- ERROR: Critical failures
- WARN: Degraded performance
- INFO: Important events
- DEBUG: Detailed diagnostics

**Structured Logging:**
```json
{
  "timestamp": "2024-01-21T10:00:00Z",
  "level": "INFO",
  "service": "expenses",
  "user_id": "507f1f77bcf86cd799439011",
  "action": "create_expense",
  "group_id": "507f1f77bcf86cd799439012",
  "amount": 1200.00,
  "latency_ms": 145
}
```

### 8.3 Alerting

**Critical Alerts:**
- Error rate > 1%
- Response time p95 > 1s
- Database connection failures
- Payment service down

**Warning Alerts:**
- Error rate > 0.5%
- Response time p95 > 500ms
- High memory usage (> 80%)
- Cache hit rate < 80%

---

## 9. Future Enhancements

### Phase 2
- Receipt OCR and auto-expense creation
- AI-powered expense categorization
- Spending analytics dashboard
- Recurring expense automation

### Phase 3
- Multi-currency support
- Integration with food delivery apps
- Bill splitting at merchant checkout
- Web dashboard for desktop users

---

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Author:** Kiran Rathod
