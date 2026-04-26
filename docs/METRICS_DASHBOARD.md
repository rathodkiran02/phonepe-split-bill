# Success Metrics Dashboard

## Overview
This document outlines the metrics tracking strategy for the PhonePe Split Bill feature, including KPIs, measurement methods, and dashboard design.

---

## 1. Primary KPIs

### 1.1 Adoption Rate

**Definition:** Percentage of target users who have created at least one group

**Formula:**
```
Adoption Rate = (Users with ≥1 group / Total target segment users) × 100
```

**Target:** 25% within 6 months

**Measurement:**
```sql
-- MongoDB Aggregation
db.users.aggregate([
  {
    $match: {
      age: { $gte: 18, $lte: 30 },
      created_at: { $gte: launch_date }
    }
  },
  {
    $lookup: {
      from: "groups",
      localField: "_id",
      foreignField: "members.user_id",
      as: "user_groups"
    }
  },
  {
    $group: {
      _id: null,
      total_users: { $sum: 1 },
      users_with_groups: {
        $sum: { $cond: [{ $gt: [{ $size: "$user_groups" }, 0] }, 1, 0] }
      }
    }
  },
  {
    $project: {
      adoption_rate: {
        $multiply: [
          { $divide: ["$users_with_groups", "$total_users"] },
          100
        ]
      }
    }
  }
])
```

**Dashboard Visualization:**
- Line chart showing adoption rate over time
- Cohort analysis by user segment
- Funnel: App install → Feature discovery → Group creation

---

### 1.2 Average Transactions per User

**Definition:** Average number of split expenses per active user per month

**Formula:**
```
Avg Transactions = Total expenses created / Monthly Active Users
```

**Target:** 12 splits per user per month

**Measurement:**
```sql
db.expenses.aggregate([
  {
    $match: {
      created_at: {
        $gte: ISODate("2024-01-01"),
        $lt: ISODate("2024-02-01")
      }
    }
  },
  {
    $group: {
      _id: "$created_by",
      expense_count: { $sum: 1 }
    }
  },
  {
    $group: {
      _id: null,
      total_expenses: { $sum: "$expense_count" },
      active_users: { $sum: 1 },
      avg_per_user: { $avg: "$expense_count" }
    }
  }
])
```

**Dashboard Visualization:**
- Bar chart: Monthly trend
- Distribution histogram: Users by transaction count
- Segmentation: Power users vs casual users

---

### 1.3 Settlement Rate

**Definition:** Percentage of expenses settled within 7 days

**Formula:**
```
Settlement Rate = (Expenses settled within 7 days / Total expenses) × 100
```

**Target:** 80% within 7 days

**Measurement:**
```sql
db.expenses.aggregate([
  {
    $match: {
      created_at: { $gte: ISODate("2024-01-01") }
    }
  },
  {
    $lookup: {
      from: "settlements",
      localField: "_id",
      foreignField: "related_expenses",
      as: "settlements"
    }
  },
  {
    $project: {
      is_settled_in_7_days: {
        $cond: [
          {
            $and: [
              { $gt: [{ $size: "$settlements" }, 0] },
              {
                $lte: [
                  {
                    $divide: [
                      {
                        $subtract: [
                          { $arrayElemAt: ["$settlements.settlement_date", 0] },
                          "$created_at"
                        ]
                      },
                      86400000
                    ]
                  },
                  7
                ]
              }
            ]
          },
          1,
          0
        ]
      }
    }
  },
  {
    $group: {
      _id: null,
      total: { $sum: 1 },
      settled_in_7_days: { $sum: "$is_settled_in_7_days" }
    }
  },
  {
    $project: {
      settlement_rate: {
        $multiply: [
          { $divide: ["$settled_in_7_days", "$total"] },
          100
        ]
      }
    }
  }
])
```

**Dashboard Visualization:**
- Gauge chart showing current rate vs target
- Time-to-settlement distribution
- Trend line over time

---

### 1.4 Support Ticket Reduction

**Definition:** Decrease in payment dispute tickets after feature launch

**Formula:**
```
Reduction = ((Tickets before - Tickets after) / Tickets before) × 100
```

**Target:** 30% reduction

**Measurement:**
```python
# Compare ticket volumes
before_launch = get_ticket_count(
    category="payment_dispute",
    start_date="2023-07-01",
    end_date="2023-12-31"
)

after_launch = get_ticket_count(
    category="payment_dispute",
    start_date="2024-01-01",
    end_date="2024-06-30"
)

reduction = ((before_launch - after_launch) / before_launch) * 100
```

**Dashboard Visualization:**
- Before/after comparison bar chart
- Ticket category breakdown
- Resolution time improvement

---

## 2. Secondary KPIs

### 2.1 Time to Split

**Definition:** Average time from expense occurrence to split creation

**Target:** < 30 seconds

**Measurement:**
```python
# Track user flow timing
expense_creation_times = []

for expense in expenses:
    time_to_split = expense.created_at - expense.date
    expense_creation_times.append(time_to_split.total_seconds())

avg_time = sum(expense_creation_times) / len(expense_creation_times)
```

### 2.2 Payment Completion Rate

**Definition:** Percentage of settlements completed instantly via PhonePe

**Target:** 70%

**Formula:**
```
Instant Settlement Rate = (Instant settlements / Total settlements) × 100
```

### 2.3 User Retention

**Definition:** Percentage of users active in month N who are also active in month N+1

**Target:** 60% month-over-month retention

**Cohort Analysis:**
```sql
db.users.aggregate([
  {
    $match: {
      created_at: {
        $gte: ISODate("2024-01-01"),
        $lt: ISODate("2024-02-01")
      }
    }
  },
  {
    $lookup: {
      from: "expenses",
      let: { user_id: "$_id" },
      pipeline: [
        {
          $match: {
            $expr: { $eq: ["$created_by", "$$user_id"] },
            created_at: {
              $gte: ISODate("2024-02-01"),
              $lt: ISODate("2024-03-01")
            }
          }
        }
      ],
      as: "next_month_activity"
    }
  },
  {
    $group: {
      _id: null,
      total_users: { $sum: 1 },
      retained_users: {
        $sum: {
          $cond: [{ $gt: [{ $size: "$next_month_activity" }, 0] }, 1, 0]
        }
      }
    }
  },
  {
    $project: {
      retention_rate: {
        $multiply: [
          { $divide: ["$retained_users", "$total_users"] },
          100
        ]
      }
    }
  }
])
```

### 2.4 Net Promoter Score (NPS)

**Definition:** Likelihood of users recommending the feature

**Target:** > 50

**Calculation:**
```
NPS = % Promoters (9-10) - % Detractors (0-6)
```

**Survey Question:**
"How likely are you to recommend PhonePe Split Bill to a friend?"
(0-10 scale)

---

## 3. Dashboard Design

### 3.1 Executive Dashboard

**Purpose:** High-level overview for leadership

**Widgets:**
1. **Adoption Rate** - Large gauge chart
2. **Monthly Active Users** - Trend line
3. **Transaction Volume** - Bar chart
4. **Revenue Impact** - ₹ value of settlements

**Refresh Rate:** Daily

---

### 3.2 Product Dashboard

**Purpose:** Detailed metrics for product team

**Sections:**

#### User Engagement
- DAU/MAU ratio
- Session duration
- Feature usage breakdown
- User journey funnel

#### Transaction Metrics
- Expenses created per day
- Average expense amount
- Split type distribution
- Category breakdown

#### Settlement Metrics
- Settlement rate by time period
- Payment method distribution
- Failed payment rate
- Average settlement amount

#### Group Metrics
- Active groups
- Average group size
- Group activity rate
- Member churn rate

**Refresh Rate:** Real-time

---

### 3.3 Engineering Dashboard

**Purpose:** System health and performance

**Metrics:**
- API response time (p50, p95, p99)
- Error rate by endpoint
- Database query performance
- Cache hit rate
- Server resource utilization

**Alerts:**
- Error rate > 1%
- Response time > 1s
- Database connection failures

**Refresh Rate:** Real-time

---

## 4. A/B Testing Framework

### 4.1 Test Scenarios

#### Test 1: Split Type Default
- **Hypothesis:** Equal split as default increases completion rate
- **Variants:**
  - A: Equal split pre-selected
  - B: No default selection
- **Metric:** Expense creation completion rate
- **Sample Size:** 10,000 users per variant
- **Duration:** 2 weeks

#### Test 2: Reminder Frequency
- **Hypothesis:** Weekly reminders increase settlement rate
- **Variants:**
  - A: No automatic reminders
  - B: Weekly reminders
  - C: 3-day reminders
- **Metric:** Settlement rate within 7 days
- **Sample Size:** 15,000 users per variant
- **Duration:** 4 weeks

#### Test 3: Settlement Optimization Display
- **Hypothesis:** Showing optimized plan increases adoption
- **Variants:**
  - A: Show individual balances only
  - B: Show optimized settlement plan
- **Metric:** Optimization plan usage rate
- **Sample Size:** 10,000 users per variant
- **Duration:** 2 weeks

### 4.2 Statistical Significance

**Minimum Detectable Effect:** 5%  
**Confidence Level:** 95%  
**Power:** 80%

**Sample Size Calculator:**
```python
from scipy.stats import norm
import math

def calculate_sample_size(baseline_rate, mde, alpha=0.05, power=0.8):
    """
    Calculate required sample size for A/B test
    
    baseline_rate: Current conversion rate (e.g., 0.15 for 15%)
    mde: Minimum detectable effect (e.g., 0.05 for 5% improvement)
    alpha: Significance level (default 0.05)
    power: Statistical power (default 0.8)
    """
    z_alpha = norm.ppf(1 - alpha/2)
    z_beta = norm.ppf(power)
    
    p1 = baseline_rate
    p2 = baseline_rate * (1 + mde)
    p_avg = (p1 + p2) / 2
    
    n = (2 * p_avg * (1 - p_avg) * (z_alpha + z_beta)**2) / (p2 - p1)**2
    
    return math.ceil(n)

# Example: 15% baseline, 5% improvement
sample_size = calculate_sample_size(0.15, 0.05)
print(f"Required sample size per variant: {sample_size}")
```

---

## 5. Analytics Implementation

### 5.1 Event Tracking

**Key Events:**
```javascript
// User events
track_event("feature_discovered", { source: "home_banner" })
track_event("group_created", { member_count: 4 })
track_event("expense_added", { amount: 1200, split_type: "equal" })
track_event("settlement_initiated", { amount: 300, method: "phonepe_upi" })
track_event("settlement_completed", { amount: 300, duration_seconds: 5 })

// System events
track_event("api_error", { endpoint: "/expenses", error_code: 500 })
track_event("payment_failed", { reason: "insufficient_balance" })
```

### 5.2 User Properties

```javascript
set_user_properties({
  "user_id": "507f1f77bcf86cd799439011",
  "signup_date": "2024-01-15",
  "total_groups": 3,
  "total_expenses": 45,
  "total_settlements": 30,
  "preferred_split_type": "equal",
  "avg_expense_amount": 450,
  "user_segment": "power_user"
})
```

### 5.3 Funnel Analysis

**Onboarding Funnel:**
```
App Install (100%)
    ↓
Feature Discovery (60%)
    ↓
Group Creation Started (40%)
    ↓
Group Created (35%)
    ↓
First Expense Added (30%)
    ↓
First Settlement (20%)
```

**Drop-off Analysis:**
- Identify where users abandon flow
- A/B test improvements at each step
- Optimize for conversion

---

## 6. Reporting Schedule

### Daily Reports
- Active users (DAU)
- Expenses created
- Settlements completed
- Error rate

### Weekly Reports
- Adoption rate progress
- User retention cohorts
- Feature usage breakdown
- Top issues and bugs

### Monthly Reports
- All primary KPIs vs targets
- A/B test results
- User feedback summary
- Roadmap recommendations

### Quarterly Business Review
- Overall feature performance
- ROI analysis
- Competitive benchmarking
- Strategic recommendations

---

## 7. Data Export & API

### 7.1 Metrics API

```http
GET /api/v1/metrics/adoption-rate
GET /api/v1/metrics/transactions-per-user
GET /api/v1/metrics/settlement-rate
GET /api/v1/metrics/support-tickets

Query Parameters:
- start_date: ISO 8601 date
- end_date: ISO 8601 date
- segment: user_segment filter
```

### 7.2 Data Export

**Formats:** CSV, JSON, Excel  
**Frequency:** On-demand or scheduled  
**Access:** Product team, leadership

---

## 8. Privacy & Compliance

### 8.1 Data Anonymization

- User IDs hashed in analytics
- PII removed from logs
- Aggregated data only in reports

### 8.2 Data Retention

- Raw events: 90 days
- Aggregated metrics: 2 years
- User consent for tracking

---

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Author:** Kiran Rathod
