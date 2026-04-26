# API Documentation

## Base URL
```
Production: https://api.phonepe.com/v1/splitbill
Staging: https://staging-api.phonepe.com/v1/splitbill
Development: http://localhost:5000/api/v1
```

## Authentication

All endpoints (except `/auth/register` and `/auth/login`) require JWT authentication.

### Headers
```http
Authorization: Bearer <jwt_token>
Content-Type: application/json
```

### Getting Token
```bash
POST /auth/login
{
  "phone_number": "+919876543210",
  "otp": "123456"
}

Response:
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "user123",
    "name": "Rohan Kumar",
    "phone_number": "+919876543210"
  }
}
```

---

## Endpoints

### 1. Authentication

#### 1.1 Register User
```http
POST /auth/register
```

**Request:**
```json
{
  "phone_number": "+919876543210",
  "name": "Rohan Kumar",
  "email": "rohan@example.com"
}
```

**Response:** `201 Created`
```json
{
  "message": "OTP sent to +919876543210",
  "otp_expires_in": 300
}
```

#### 1.2 Verify OTP & Login
```http
POST /auth/login
```

**Request:**
```json
{
  "phone_number": "+919876543210",
  "otp": "123456"
}
```

**Response:** `200 OK`
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "phonepe_id": "rohan@phonepe",
    "name": "Rohan Kumar",
    "phone_number": "+919876543210",
    "email": "rohan@example.com",
    "profile_picture": "https://cdn.phonepe.com/users/user123.jpg"
  }
}
```

---

### 2. Groups

#### 2.1 Create Group
```http
POST /groups
```

**Request:**
```json
{
  "name": "Roommates",
  "description": "PG expenses",
  "members": [
    {
      "phone_number": "+919876543211",
      "name": "Amit Sharma"
    },
    {
      "phone_number": "+919876543212",
      "name": "Priya Singh"
    }
  ]
}
```

**Response:** `201 Created`
```json
{
  "id": "507f1f77bcf86cd799439012",
  "name": "Roommates",
  "description": "PG expenses",
  "created_by": {
    "id": "507f1f77bcf86cd799439011",
    "name": "Rohan Kumar"
  },
  "members": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "name": "Rohan Kumar",
      "role": "admin",
      "joined_at": "2024-01-15T10:30:00Z"
    },
    {
      "user_id": "507f1f77bcf86cd799439013",
      "name": "Amit Sharma",
      "role": "member",
      "joined_at": "2024-01-15T10:30:00Z"
    }
  ],
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### 2.2 Get User's Groups
```http
GET /groups
```

**Query Parameters:**
- `page` (optional): Page number (default: 1)
- `limit` (optional): Items per page (default: 20)

**Response:** `200 OK`
```json
{
  "groups": [
    {
      "id": "507f1f77bcf86cd799439012",
      "name": "Roommates",
      "description": "PG expenses",
      "member_count": 4,
      "total_expenses": 45,
      "your_balance": -450.00,
      "last_activity": "2024-01-20T18:30:00Z",
      "avatar": "https://cdn.phonepe.com/groups/group123.jpg"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 3,
    "pages": 1
  }
}
```

#### 2.3 Get Group Details
```http
GET /groups/{group_id}
```

**Response:** `200 OK`
```json
{
  "id": "507f1f77bcf86cd799439012",
  "name": "Roommates",
  "description": "PG expenses",
  "created_by": {
    "id": "507f1f77bcf86cd799439011",
    "name": "Rohan Kumar"
  },
  "members": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "name": "Rohan Kumar",
      "phone_number": "+919876543210",
      "role": "admin",
      "is_active": true
    }
  ],
  "stats": {
    "total_expenses": 45,
    "total_amount": 67500.00,
    "last_expense_at": "2024-01-20T18:30:00Z"
  },
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### 2.4 Add Member to Group
```http
POST /groups/{group_id}/members
```

**Request:**
```json
{
  "phone_number": "+919876543214",
  "name": "Neha Gupta"
}
```

**Response:** `200 OK`
```json
{
  "message": "Member added successfully",
  "member": {
    "user_id": "507f1f77bcf86cd799439015",
    "name": "Neha Gupta",
    "role": "member",
    "joined_at": "2024-01-21T10:00:00Z"
  }
}
```

#### 2.5 Remove Member from Group
```http
DELETE /groups/{group_id}/members/{user_id}
```

**Response:** `200 OK`
```json
{
  "message": "Member removed successfully"
}
```

**Error:** `400 Bad Request` (if unsettled balances)
```json
{
  "error": "Cannot remove member with unsettled balances",
  "balance": -450.00
}
```

---

### 3. Expenses

#### 3.1 Create Expense
```http
POST /expenses
```

**Request (Equal Split):**
```json
{
  "group_id": "507f1f77bcf86cd799439012",
  "description": "Dinner at Barbeque Nation",
  "amount": 1200.00,
  "category": "food",
  "date": "2024-01-20T18:30:00Z",
  "payers": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "amount": 1200.00
    }
  ],
  "split_type": "equal",
  "split_among": [
    "507f1f77bcf86cd799439011",
    "507f1f77bcf86cd799439013",
    "507f1f77bcf86cd799439014",
    "507f1f77bcf86cd799439015"
  ]
}
```

**Request (Unequal Split):**
```json
{
  "group_id": "507f1f77bcf86cd799439012",
  "description": "Groceries",
  "amount": 2000.00,
  "category": "groceries",
  "date": "2024-01-20T18:30:00Z",
  "payers": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "amount": 2000.00
    }
  ],
  "split_type": "unequal",
  "splits": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "amount": 800.00
    },
    {
      "user_id": "507f1f77bcf86cd799439013",
      "amount": 1200.00
    }
  ]
}
```

**Response:** `201 Created`
```json
{
  "id": "507f1f77bcf86cd799439020",
  "group_id": "507f1f77bcf86cd799439012",
  "description": "Dinner at Barbeque Nation",
  "amount": 1200.00,
  "category": "food",
  "date": "2024-01-20T18:30:00Z",
  "created_by": {
    "id": "507f1f77bcf86cd799439011",
    "name": "Rohan Kumar"
  },
  "payers": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "name": "Rohan Kumar",
      "amount": 1200.00
    }
  ],
  "splits": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "name": "Rohan Kumar",
      "amount": 300.00,
      "is_settled": true
    },
    {
      "user_id": "507f1f77bcf86cd799439013",
      "name": "Amit Sharma",
      "amount": 300.00,
      "is_settled": false
    }
  ],
  "created_at": "2024-01-20T18:35:00Z"
}
```

#### 3.2 Get Expenses
```http
GET /expenses
```

**Query Parameters:**
- `group_id` (optional): Filter by group
- `category` (optional): Filter by category
- `from_date` (optional): Start date (ISO 8601)
- `to_date` (optional): End date (ISO 8601)
- `page` (optional): Page number
- `limit` (optional): Items per page

**Response:** `200 OK`
```json
{
  "expenses": [
    {
      "id": "507f1f77bcf86cd799439020",
      "group_id": "507f1f77bcf86cd799439012",
      "group_name": "Roommates",
      "description": "Dinner at Barbeque Nation",
      "amount": 1200.00,
      "category": "food",
      "date": "2024-01-20T18:30:00Z",
      "created_by": {
        "id": "507f1f77bcf86cd799439011",
        "name": "Rohan Kumar"
      },
      "your_share": 300.00,
      "is_settled": false
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 45,
    "pages": 3
  }
}
```

#### 3.3 Get Expense Details
```http
GET /expenses/{expense_id}
```

**Response:** `200 OK`
```json
{
  "id": "507f1f77bcf86cd799439020",
  "group_id": "507f1f77bcf86cd799439012",
  "description": "Dinner at Barbeque Nation",
  "amount": 1200.00,
  "category": "food",
  "date": "2024-01-20T18:30:00Z",
  "created_by": {
    "id": "507f1f77bcf86cd799439011",
    "name": "Rohan Kumar"
  },
  "payers": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "name": "Rohan Kumar",
      "amount": 1200.00
    }
  ],
  "splits": [
    {
      "user_id": "507f1f77bcf86cd799439011",
      "name": "Rohan Kumar",
      "amount": 300.00,
      "percentage": 25.0,
      "is_settled": true
    }
  ],
  "receipt": {
    "url": "https://cdn.phonepe.com/receipts/receipt123.jpg"
  },
  "notes": "Birthday dinner",
  "created_at": "2024-01-20T18:35:00Z"
}
```

#### 3.4 Update Expense
```http
PUT /expenses/{expense_id}
```

**Request:**
```json
{
  "description": "Dinner at Barbeque Nation (Updated)",
  "amount": 1300.00,
  "notes": "Added dessert"
}
```

**Response:** `200 OK`
```json
{
  "message": "Expense updated successfully",
  "expense": { /* updated expense object */ }
}
```

#### 3.5 Delete Expense
```http
DELETE /expenses/{expense_id}
```

**Response:** `200 OK`
```json
{
  "message": "Expense deleted successfully"
}
```

---

### 4. Balances & Settlements

#### 4.1 Get Group Balances
```http
GET /groups/{group_id}/balances
```

**Response:** `200 OK`
```json
{
  "group_id": "507f1f77bcf86cd799439012",
  "your_balance": {
    "total_owed_to_you": 900.00,
    "total_you_owe": 450.00,
    "net_balance": 450.00
  },
  "balances": [
    {
      "user_id": "507f1f77bcf86cd799439013",
      "name": "Amit Sharma",
      "amount": 300.00,
      "type": "owes_you"
    },
    {
      "user_id": "507f1f77bcf86cd799439014",
      "name": "Priya Singh",
      "amount": -450.00,
      "type": "you_owe"
    }
  ],
  "updated_at": "2024-01-21T10:00:00Z"
}
```

#### 4.2 Get Optimized Settlement Plan
```http
GET /settlements/optimize/{group_id}
```

**Response:** `200 OK`
```json
{
  "group_id": "507f1f77bcf86cd799439012",
  "current_transactions": 6,
  "optimized_transactions": 3,
  "savings": 3,
  "plan": [
    {
      "from": {
        "user_id": "507f1f77bcf86cd799439013",
        "name": "Amit Sharma"
      },
      "to": {
        "user_id": "507f1f77bcf86cd799439011",
        "name": "Rohan Kumar"
      },
      "amount": 450.00
    }
  ]
}
```

#### 4.3 Record Settlement
```http
POST /settlements
```

**Request:**
```json
{
  "group_id": "507f1f77bcf86cd799439012",
  "from_user_id": "507f1f77bcf86cd799439013",
  "to_user_id": "507f1f77bcf86cd799439011",
  "amount": 300.00,
  "payment_method": "phonepe_upi",
  "transaction_id": "TXN123456789"
}
```

**Response:** `201 Created`
```json
{
  "id": "507f1f77bcf86cd799439030",
  "group_id": "507f1f77bcf86cd799439012",
  "from_user": {
    "id": "507f1f77bcf86cd799439013",
    "name": "Amit Sharma"
  },
  "to_user": {
    "id": "507f1f77bcf86cd799439011",
    "name": "Rohan Kumar"
  },
  "amount": 300.00,
  "payment": {
    "method": "phonepe_upi",
    "transaction_id": "TXN123456789",
    "status": "success"
  },
  "settlement_date": "2024-01-21T10:00:00Z",
  "receipt_url": "https://cdn.phonepe.com/settlements/receipt123.pdf"
}
```

#### 4.4 Get Settlement History
```http
GET /settlements
```

**Query Parameters:**
- `group_id` (optional): Filter by group
- `from_date` (optional): Start date
- `to_date` (optional): End date

**Response:** `200 OK`
```json
{
  "settlements": [
    {
      "id": "507f1f77bcf86cd799439030",
      "group_id": "507f1f77bcf86cd799439012",
      "group_name": "Roommates",
      "from_user": {
        "id": "507f1f77bcf86cd799439013",
        "name": "Amit Sharma"
      },
      "to_user": {
        "id": "507f1f77bcf86cd799439011",
        "name": "Rohan Kumar"
      },
      "amount": 300.00,
      "settlement_date": "2024-01-21T10:00:00Z",
      "status": "success"
    }
  ]
}
```

---

### 5. Notifications

#### 5.1 Get Notifications
```http
GET /notifications
```

**Query Parameters:**
- `unread_only` (optional): true/false
- `page` (optional): Page number
- `limit` (optional): Items per page

**Response:** `200 OK`
```json
{
  "notifications": [
    {
      "id": "507f1f77bcf86cd799439040",
      "type": "expense_added",
      "title": "New expense added",
      "message": "Amit added ₹500 for 'Groceries'",
      "created_at": "2024-01-21T10:00:00Z",
      "is_read": false,
      "data": {
        "group_id": "507f1f77bcf86cd799439012",
        "expense_id": "507f1f77bcf86cd799439020",
        "amount": 125.00
      }
    }
  ],
  "unread_count": 5
}
```

#### 5.2 Mark Notification as Read
```http
PUT /notifications/{notification_id}/read
```

**Response:** `200 OK`
```json
{
  "message": "Notification marked as read"
}
```

#### 5.3 Send Reminder
```http
POST /notifications/remind
```

**Request:**
```json
{
  "group_id": "507f1f77bcf86cd799439012",
  "user_id": "507f1f77bcf86cd799439013",
  "amount": 450.00,
  "message": "Hey, gentle reminder for the pending ₹450"
}
```

**Response:** `200 OK`
```json
{
  "message": "Reminder sent successfully",
  "next_reminder_allowed_at": "2024-01-24T10:00:00Z"
}
```

---

## Error Responses

### Standard Error Format
```json
{
  "error": {
    "code": "INVALID_REQUEST",
    "message": "Amount must be greater than 0",
    "field": "amount"
  }
}
```

### Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_REQUEST` | 400 | Invalid request parameters |
| `UNAUTHORIZED` | 401 | Missing or invalid token |
| `FORBIDDEN` | 403 | Insufficient permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `CONFLICT` | 409 | Resource conflict (e.g., duplicate) |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Server error |

---

## Rate Limiting

- **Default**: 100 requests per minute per user
- **Payment endpoints**: 10 requests per minute
- **Reminder endpoint**: 1 request per 3 days per user

**Headers:**
```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1642857600
```

---

## Webhooks (Future)

### Event Types
- `expense.created`
- `expense.updated`
- `expense.deleted`
- `settlement.completed`
- `member.added`
- `member.removed`

---

## Postman Collection

Import this collection for testing:
```
https://api.phonepe.com/v1/splitbill/postman-collection.json
```

---

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Author:** Kiran Rathod
