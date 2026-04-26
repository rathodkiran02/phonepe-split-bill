# Database Schema Design

## Overview
This document outlines the database schema for the PhonePe Split Bill feature using MongoDB.

## Design Principles
- **Denormalization**: Optimize for read-heavy operations
- **Embedding**: Reduce joins for frequently accessed data
- **Indexing**: Fast queries on common access patterns
- **Scalability**: Sharding strategy by user_id

---

## Collections

### 1. Users Collection

```javascript
{
  "_id": ObjectId("..."),
  "phonepe_id": "user123@phonepe",
  "phone_number": "+919876543210",
  "name": "Rohan Kumar",
  "email": "rohan@example.com",
  "profile_picture": "https://cdn.phonepe.com/users/user123.jpg",
  "created_at": ISODate("2024-01-15T10:30:00Z"),
  "updated_at": ISODate("2024-01-15T10:30:00Z"),
  "preferences": {
    "notifications_enabled": true,
    "default_currency": "INR",
    "language": "en"
  },
  "groups": [
    ObjectId("group1"),
    ObjectId("group2")
  ]
}
```

**Indexes:**
- `phonepe_id` (unique)
- `phone_number` (unique)
- `groups` (multikey)

---

### 2. Groups Collection

```javascript
{
  "_id": ObjectId("..."),
  "name": "Roommates",
  "description": "PG expenses",
  "avatar": "https://cdn.phonepe.com/groups/group123.jpg",
  "created_by": ObjectId("user1"),
  "created_at": ISODate("2024-01-15T10:30:00Z"),
  "updated_at": ISODate("2024-01-15T10:30:00Z"),
  "members": [
    {
      "user_id": ObjectId("user1"),
      "name": "Rohan Kumar",
      "phone_number": "+919876543210",
      "role": "admin",
      "joined_at": ISODate("2024-01-15T10:30:00Z"),
      "is_active": true
    },
    {
      "user_id": ObjectId("user2"),
      "name": "Amit Sharma",
      "phone_number": "+919876543211",
      "role": "member",
      "joined_at": ISODate("2024-01-15T11:00:00Z"),
      "is_active": true
    }
  ],
  "settings": {
    "currency": "INR",
    "simplify_debts": true,
    "allow_member_add_expense": true
  },
  "stats": {
    "total_expenses": 45,
    "total_amount": 67500.00,
    "last_expense_at": ISODate("2024-01-20T18:30:00Z")
  }
}
```

**Indexes:**
- `created_by`
- `members.user_id` (multikey)
- `created_at`

**Design Notes:**
- Members embedded for fast access
- Stats denormalized for dashboard performance
- Soft delete via `is_active` flag

---

### 3. Expenses Collection

```javascript
{
  "_id": ObjectId("..."),
  "group_id": ObjectId("group1"),
  "description": "Dinner at Barbeque Nation",
  "amount": 1200.00,
  "currency": "INR",
  "category": "food",
  "date": ISODate("2024-01-20T18:30:00Z"),
  "created_by": ObjectId("user1"),
  "created_at": ISODate("2024-01-20T18:35:00Z"),
  "updated_at": ISODate("2024-01-20T18:35:00Z"),
  
  "payers": [
    {
      "user_id": ObjectId("user1"),
      "name": "Rohan Kumar",
      "amount": 1200.00
    }
  ],
  
  "splits": [
    {
      "user_id": ObjectId("user1"),
      "name": "Rohan Kumar",
      "amount": 300.00,
      "percentage": 25.0,
      "is_settled": true
    },
    {
      "user_id": ObjectId("user2"),
      "name": "Amit Sharma",
      "amount": 300.00,
      "percentage": 25.0,
      "is_settled": false
    },
    {
      "user_id": ObjectId("user3"),
      "name": "Priya Singh",
      "amount": 300.00,
      "percentage": 25.0,
      "is_settled": false
    },
    {
      "user_id": ObjectId("user4"),
      "name": "Neha Gupta",
      "amount": 300.00,
      "percentage": 25.0,
      "is_settled": false
    }
  ],
  
  "split_type": "equal", // equal, unequal, percentage, shares
  
  "receipt": {
    "url": "https://cdn.phonepe.com/receipts/receipt123.jpg",
    "uploaded_at": ISODate("2024-01-20T18:35:00Z")
  },
  
  "notes": "Birthday dinner",
  
  "is_deleted": false,
  "deleted_at": null,
  
  "edit_history": [
    {
      "edited_by": ObjectId("user1"),
      "edited_at": ISODate("2024-01-20T19:00:00Z"),
      "changes": {
        "amount": { "old": 1000.00, "new": 1200.00 }
      }
    }
  ]
}
```

**Indexes:**
- `group_id` + `date` (compound, for group expense history)
- `created_by`
- `splits.user_id` (multikey, for user's expenses)
- `category`
- `is_deleted`

**Design Notes:**
- Payers array supports multiple payers
- Splits embedded for atomic updates
- Edit history for audit trail
- Soft delete preserves data integrity

---

### 4. Settlements Collection

```javascript
{
  "_id": ObjectId("..."),
  "group_id": ObjectId("group1"),
  "from_user": {
    "user_id": ObjectId("user2"),
    "name": "Amit Sharma"
  },
  "to_user": {
    "user_id": ObjectId("user1"),
    "name": "Rohan Kumar"
  },
  "amount": 300.00,
  "currency": "INR",
  "settlement_date": ISODate("2024-01-21T10:00:00Z"),
  "created_at": ISODate("2024-01-21T10:00:00Z"),
  
  "payment": {
    "method": "phonepe_upi",
    "transaction_id": "TXN123456789",
    "upi_id": "amit@phonepe",
    "status": "success", // pending, success, failed
    "processed_at": ISODate("2024-01-21T10:00:05Z")
  },
  
  "related_expenses": [
    ObjectId("expense1"),
    ObjectId("expense2")
  ],
  
  "notes": "Settled via PhonePe",
  
  "receipt_url": "https://cdn.phonepe.com/settlements/receipt123.pdf"
}
```

**Indexes:**
- `group_id` + `settlement_date` (compound)
- `from_user.user_id`
- `to_user.user_id`
- `payment.transaction_id` (unique)
- `payment.status`

**Design Notes:**
- Immutable records (no updates after creation)
- Links to related expenses for traceability
- Payment details embedded for quick access

---

### 5. Balances Collection (Materialized View)

```javascript
{
  "_id": ObjectId("..."),
  "group_id": ObjectId("group1"),
  "user_id": ObjectId("user1"),
  "balances": [
    {
      "with_user_id": ObjectId("user2"),
      "with_user_name": "Amit Sharma",
      "amount": 450.00, // positive = owed to me, negative = I owe
      "last_updated": ISODate("2024-01-21T10:00:00Z")
    },
    {
      "with_user_id": ObjectId("user3"),
      "amount": -200.00,
      "with_user_name": "Priya Singh",
      "last_updated": ISODate("2024-01-20T15:00:00Z")
    }
  ],
  "total_owed_to_me": 450.00,
  "total_i_owe": 200.00,
  "net_balance": 250.00,
  "updated_at": ISODate("2024-01-21T10:00:00Z")
}
```

**Indexes:**
- `group_id` + `user_id` (compound, unique)
- `user_id` (for cross-group balances)

**Design Notes:**
- Denormalized for O(1) balance lookups
- Updated via background job after expense/settlement
- Eventual consistency acceptable (< 1 second lag)

---

### 6. Notifications Collection

```javascript
{
  "_id": ObjectId("..."),
  "user_id": ObjectId("user1"),
  "type": "expense_added", // expense_added, payment_received, reminder, settlement_request
  "title": "New expense added",
  "message": "Amit added ₹500 for 'Groceries'",
  "created_at": ISODate("2024-01-21T10:00:00Z"),
  "read_at": null,
  "is_read": false,
  
  "data": {
    "group_id": ObjectId("group1"),
    "expense_id": ObjectId("expense1"),
    "amount": 125.00,
    "action_url": "/groups/group1/expenses/expense1"
  },
  
  "delivery": {
    "push_sent": true,
    "push_sent_at": ISODate("2024-01-21T10:00:01Z"),
    "email_sent": false
  }
}
```

**Indexes:**
- `user_id` + `created_at` (compound)
- `is_read`
- `type`

**Design Notes:**
- TTL index: auto-delete after 90 days
- Separate collection for scalability
- Delivery status tracked for debugging

---

## Entity Relationship Diagram

```
┌─────────────┐         ┌─────────────┐
│    Users    │────────▶│   Groups    │
│             │  member │             │
└─────────────┘    of   └─────────────┘
       │                       │
       │                       │
       │ creates               │ contains
       │                       │
       ▼                       ▼
┌─────────────┐         ┌─────────────┐
│  Expenses   │         │ Settlements │
│             │◀────────│             │
└─────────────┘ settles └─────────────┘
       │
       │ updates
       ▼
┌─────────────┐
│  Balances   │
│ (Computed)  │
└─────────────┘
```

---

## Data Access Patterns

### 1. View Group Dashboard
**Query:**
```javascript
// Get group details
db.groups.findOne({ _id: groupId })

// Get recent expenses
db.expenses.find({ 
  group_id: groupId, 
  is_deleted: false 
})
.sort({ date: -1 })
.limit(20)

// Get user's balance in group
db.balances.findOne({ 
  group_id: groupId, 
  user_id: userId 
})
```

**Performance:** < 50ms (with indexes)

---

### 2. Add Expense
**Operations:**
```javascript
// 1. Insert expense
db.expenses.insertOne(expenseDoc)

// 2. Update group stats (async)
db.groups.updateOne(
  { _id: groupId },
  { 
    $inc: { 
      "stats.total_expenses": 1,
      "stats.total_amount": amount
    },
    $set: { "stats.last_expense_at": new Date() }
  }
)

// 3. Recalculate balances (async job)
updateBalances(groupId, expenseId)

// 4. Send notifications (async)
notifyGroupMembers(groupId, expenseId)
```

**Performance:** < 100ms (synchronous part)

---

### 3. Settle Payment
**Operations:**
```javascript
// 1. Create settlement record
db.settlements.insertOne(settlementDoc)

// 2. Update expense splits (mark as settled)
db.expenses.updateMany(
  { 
    group_id: groupId,
    "splits.user_id": fromUserId
  },
  { 
    $set: { "splits.$.is_settled": true }
  }
)

// 3. Update balances
db.balances.updateOne(
  { group_id: groupId, user_id: fromUserId },
  { $inc: { "balances.$[elem].amount": -amount } },
  { arrayFilters: [{ "elem.with_user_id": toUserId }] }
)

// 4. Notify recipient
notifyUser(toUserId, "payment_received", amount)
```

**Performance:** < 200ms (with transaction)

---

## Sharding Strategy

### Shard Key: `user_id`

**Rationale:**
- Most queries filter by user_id or group_id
- Groups are user-centric (users query their groups)
- Even distribution (millions of users)

**Collections to Shard:**
- `expenses` (shard by `created_by`)
- `balances` (shard by `user_id`)
- `notifications` (shard by `user_id`)

**Collections NOT to Shard:**
- `users` (small, frequently accessed)
- `groups` (moderate size, can replicate)

---

## Backup & Recovery

### Backup Strategy
- **Full Backup**: Daily at 2 AM IST
- **Incremental Backup**: Every 6 hours
- **Retention**: 30 days
- **Storage**: AWS S3 with versioning

### Point-in-Time Recovery
- Oplog retention: 48 hours
- Can restore to any point within 48 hours

---

## Data Retention Policy

| Collection | Retention | Reason |
|------------|-----------|--------|
| `users` | Indefinite | Account data |
| `groups` | Indefinite | Historical reference |
| `expenses` | 7 years | Financial compliance |
| `settlements` | 7 years | Financial compliance |
| `balances` | Indefinite | Active balances |
| `notifications` | 90 days | TTL index |

---

## Sample Queries

### 1. Get User's Total Balance Across All Groups
```javascript
db.balances.aggregate([
  { $match: { user_id: ObjectId("user1") } },
  { $group: {
      _id: null,
      total_owed_to_me: { $sum: "$total_owed_to_me" },
      total_i_owe: { $sum: "$total_i_owe" },
      net_balance: { $sum: "$net_balance" }
  }}
])
```

### 2. Get Group Expense Summary by Category
```javascript
db.expenses.aggregate([
  { $match: { 
      group_id: ObjectId("group1"),
      is_deleted: false
  }},
  { $group: {
      _id: "$category",
      total_amount: { $sum: "$amount" },
      count: { $sum: 1 }
  }},
  { $sort: { total_amount: -1 } }
])
```

### 3. Get Unsettled Expenses for User
```javascript
db.expenses.find({
  "splits": {
    $elemMatch: {
      user_id: ObjectId("user1"),
      is_settled: false
    }
  },
  is_deleted: false
})
```

### 4. Optimize Settlement Plan (Graph Algorithm)
```javascript
// Fetch all balances in group
db.balances.find({ group_id: ObjectId("group1") })

// Process in application layer using graph algorithm
// to minimize number of transactions
```

---

## Performance Optimization

### 1. Indexes
- All foreign keys indexed
- Compound indexes for common query patterns
- Multikey indexes for embedded arrays

### 2. Caching (Redis)
- Group details: 5 min TTL
- User balances: 1 min TTL
- Recent expenses: 2 min TTL

### 3. Denormalization
- User names in expenses (avoid joins)
- Group stats pre-calculated
- Balances materialized

### 4. Async Processing
- Balance recalculation
- Notification delivery
- Analytics aggregation

---

## Migration Strategy

### Phase 1: Schema Creation
- Create collections with indexes
- Set up sharding
- Configure backups

### Phase 2: Data Migration (if applicable)
- Migrate existing user data
- Validate data integrity
- Run parallel for 1 week

### Phase 3: Cutover
- Switch traffic to new schema
- Monitor performance
- Rollback plan ready

---

## Monitoring & Alerts

### Key Metrics
- Query response time (p50, p95, p99)
- Index hit ratio (> 95%)
- Replication lag (< 1 second)
- Disk usage (< 80%)

### Alerts
- Slow queries (> 1 second)
- High error rate (> 1%)
- Replication lag (> 5 seconds)
- Disk usage (> 85%)

---

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Author:** Kiran Rathod
