# Product Requirements Document (PRD)
## Split Bill Feature for PhonePe

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Author:** Kiran Rathod  
**Status:** Draft

---

## 1. Executive Summary

### 1.1 Overview
The Split Bill feature enables PhonePe users to seamlessly split expenses with friends, roommates, and groups, with integrated payment settlement. This feature targets the 60M+ college students and young professionals in India who regularly share expenses.

### 1.2 Business Objectives
- **Increase User Engagement**: Drive 25% adoption in target segment within 6 months
- **Transaction Volume**: Generate 150M+ split transactions annually
- **Retention**: Improve 30-day retention by 15% for target users
- **Revenue**: Enable ₹5000 Cr+ in peer-to-peer settlements annually

### 1.3 Success Criteria
- 25% adoption rate among 18-30 age group
- 12+ split transactions per active user per month
- 80% settlement completion within 7 days
- 30% reduction in payment dispute support tickets

---

## 2. Problem Statement

### 2.1 User Pain Points

#### Primary Problems
1. **Manual Tracking Burden**
   - Users maintain expenses in notes, spreadsheets, or memory
   - Error-prone calculations lead to disputes
   - Time-consuming reconciliation at month-end

2. **Settlement Friction**
   - Complex calculations: "Who owes whom how much?"
   - Multiple apps needed: tracking (Splitwise) + payment (PhonePe)
   - Delayed settlements due to lack of payment integration

3. **Trust & Transparency Issues**
   - No verifiable record of expenses
   - Disputes over "who paid what"
   - Awkward conversations about money

4. **Group Management Complexity**
   - Managing multiple groups (roommates, trip friends, office lunch)
   - Overlapping expenses across groups
   - No clear overview of total dues

#### Secondary Problems
- Difficulty in unequal splits (e.g., someone didn't order drinks)
- No receipt storage for future reference
- Lack of spending insights across groups

### 2.2 Market Gap Analysis

| Solution | Tracking | Payment | Integration | Gap |
|----------|----------|---------|-------------|-----|
| **Splitwise** | ✅ Excellent | ❌ No | ❌ External | No payment integration |
| **Google Pay** | ❌ No | ✅ Excellent | ✅ Native | No expense tracking |
| **WhatsApp** | ⚠️ Manual | ⚠️ Via UPI | ⚠️ Fragmented | No structured tracking |
| **PhonePe (Current)** | ❌ No | ✅ Excellent | ✅ Native | **Missing split feature** |

**Opportunity**: Combine Splitwise's tracking with PhonePe's payment infrastructure

---

## 3. User Personas

### 3.1 Primary Persona: "College Rohan"

**Demographics**
- Age: 20
- Occupation: Engineering Student
- Location: Bangalore
- Income: ₹5,000/month (pocket money)

**Behaviors**
- Shares PG with 3 roommates
- Orders food online 4-5 times/week
- Takes weekend trips with friends
- Uses PhonePe for all digital payments

**Pain Points**
- Forgets who paid for last night's dinner
- Awkward asking roommates for money
- Loses track of monthly shared expenses
- Maintains messy notes for tracking

**Goals**
- Quick expense logging without friction
- Automatic calculation of dues
- Instant settlement via PhonePe
- Avoid money-related conflicts

**Quote**: *"I just want to split the bill and pay instantly, without the awkward math and follow-ups"*

### 3.2 Secondary Persona: "Working Priya"

**Demographics**
- Age: 26
- Occupation: Marketing Manager
- Location: Mumbai
- Income: ₹60,000/month

**Behaviors**
- Shares 2BHK with colleague
- Regular office lunch groups
- Monthly trips with friend circle
- Prefers digital payments

**Pain Points**
- Managing multiple expense groups
- Month-end reconciliation takes hours
- Colleagues delay payments
- No visibility into spending patterns

**Goals**
- Organized expense tracking across groups
- Automated reminders for pending dues
- Spending insights and budgeting
- Professional expense management

**Quote**: *"I need a single place to track all my shared expenses and settle them without chasing people"*

---

## 4. User Stories & Acceptance Criteria

### 4.1 Epic 1: Group Management

#### Story 1.1: Create Group
**As a** PhonePe user  
**I want to** create an expense group  
**So that** I can track shared expenses with specific people

**Acceptance Criteria:**
- ✅ User can create group with name and optional description
- ✅ User can add members via phone number or PhonePe ID
- ✅ Group creator becomes admin by default
- ✅ Members receive notification to join group
- ✅ Group supports 2-50 members
- ✅ User can set group avatar/icon

**Priority:** P0 (Must Have)

#### Story 1.2: Manage Group Members
**As a** group admin  
**I want to** add/remove members  
**So that** I can keep the group updated

**Acceptance Criteria:**
- ✅ Admin can add new members anytime
- ✅ Admin can remove members (with pending settlement check)
- ✅ Members can leave group (after settling dues)
- ✅ System prevents removal if unsettled balances exist
- ✅ All members notified of membership changes

**Priority:** P0 (Must Have)

---

### 4.2 Epic 2: Expense Management

#### Story 2.1: Add Expense
**As a** group member  
**I want to** add an expense  
**So that** everyone knows what was spent

**Acceptance Criteria:**
- ✅ User can enter amount, description, and date
- ✅ User can select who paid (single or multiple payers)
- ✅ User can select split type: Equal, Unequal, Percentage, Shares
- ✅ User can attach receipt image (optional)
- ✅ User can categorize expense (Food, Travel, Utilities, etc.)
- ✅ System validates total split equals expense amount
- ✅ All group members receive notification
- ✅ Expense appears in group feed immediately

**Priority:** P0 (Must Have)

**Example Scenarios:**
```
Scenario 1: Equal Split
- Rohan paid ₹1200 for dinner
- Split equally among 4 people
- Each owes Rohan ₹300

Scenario 2: Unequal Split
- Priya paid ₹2000 for groceries
- Priya: ₹800, Roommate: ₹1200
- Roommate owes Priya ₹1200

Scenario 3: Multiple Payers
- Trip expense ₹10,000
- Rohan paid ₹6000, Amit paid ₹4000
- Split equally among 5 people (₹2000 each)
```

#### Story 2.2: Edit/Delete Expense
**As a** expense creator  
**I want to** edit or delete an expense  
**So that** I can correct mistakes

**Acceptance Criteria:**
- ✅ Only expense creator can edit/delete within 24 hours
- ✅ Group admin can edit/delete anytime
- ✅ Edit updates all related balances automatically
- ✅ Delete requires confirmation
- ✅ All members notified of changes
- ✅ Audit trail maintained for edits

**Priority:** P1 (Should Have)

#### Story 2.3: View Expense History
**As a** group member  
**I want to** view all expenses  
**So that** I can track spending

**Acceptance Criteria:**
- ✅ Chronological list of all expenses
- ✅ Filter by date range, category, member
- ✅ Search by description
- ✅ Show who paid and split details
- ✅ Display attached receipts
- ✅ Export to PDF/CSV

**Priority:** P1 (Should Have)

---

### 4.3 Epic 3: Balance & Settlement

#### Story 3.1: View Balances
**As a** group member  
**I want to** see who owes whom  
**So that** I know my dues

**Acceptance Criteria:**
- ✅ Dashboard shows "You owe" and "You are owed" separately
- ✅ Color coding: Red (owe), Green (owed), Gray (settled)
- ✅ Amount displayed prominently
- ✅ Tap to see breakdown by expense
- ✅ Real-time updates on new expenses
- ✅ Total balance across all groups visible

**Priority:** P0 (Must Have)

**UI Mock:**
```
┌─────────────────────────────┐
│  Roommates Group            │
├─────────────────────────────┤
│  You owe                    │
│  ↓ Rohan        ₹450  [Pay] │
│  ↓ Amit         ₹200  [Pay] │
├─────────────────────────────┤
│  You are owed               │
│  ↑ Priya        ₹300 [Remind]│
└─────────────────────────────┘
```

#### Story 3.2: Settle Up
**As a** user with dues  
**I want to** pay my share instantly  
**So that** I can clear my balance

**Acceptance Criteria:**
- ✅ One-tap payment via PhonePe UPI
- ✅ Payment amount pre-filled
- ✅ Option to pay partial amount
- ✅ Payment confirmation updates balance immediately
- ✅ Both parties receive notification
- ✅ Transaction recorded in expense history
- ✅ Receipt generated automatically

**Priority:** P0 (Must Have)

#### Story 3.3: Optimize Settlements
**As a** group with complex dues  
**I want to** see simplified settlement plan  
**So that** we minimize number of transactions

**Acceptance Criteria:**
- ✅ System calculates minimum transactions needed
- ✅ Shows "Optimized Settlement Plan"
- ✅ Example: Instead of A→B, B→C, C→A, shows A→C directly
- ✅ User can choose to follow plan or pay individually
- ✅ Algorithm handles circular debts

**Priority:** P1 (Should Have)

**Example:**
```
Before Optimization:
- Rohan owes Priya ₹300
- Priya owes Amit ₹300
- Amit owes Rohan ₹300

After Optimization:
- No transactions needed (circular debt cancels out)
```

---

### 4.4 Epic 4: Notifications & Reminders

#### Story 4.1: Expense Notifications
**As a** group member  
**I want to** receive notifications for new expenses  
**So that** I stay updated

**Acceptance Criteria:**
- ✅ Push notification when expense added
- ✅ Shows amount, description, who paid
- ✅ Tap to view expense details
- ✅ In-app notification badge
- ✅ Option to mute group notifications

**Priority:** P0 (Must Have)

#### Story 4.2: Payment Reminders
**As a** user who is owed money  
**I want to** send gentle reminders  
**So that** I get paid without awkwardness

**Acceptance Criteria:**
- ✅ "Send Reminder" button on balance screen
- ✅ Polite pre-written message templates
- ✅ Limit: 1 reminder per 3 days per person
- ✅ Reminder sent via push notification
- ✅ Option to add custom message

**Priority:** P1 (Should Have)

---

## 5. Functional Requirements

### 5.1 Core Features (MVP)

| Feature | Description | Priority |
|---------|-------------|----------|
| **Group Creation** | Create groups with 2-50 members | P0 |
| **Add Expense** | Log expenses with multiple split types | P0 |
| **Balance Calculation** | Real-time balance updates | P0 |
| **Payment Integration** | Settle via PhonePe UPI | P0 |
| **Expense History** | View past expenses with filters | P0 |
| **Notifications** | Push notifications for expenses | P0 |

### 5.2 Split Types Supported

1. **Equal Split**: Divide amount equally among all members
2. **Unequal Split**: Custom amount for each person
3. **Percentage Split**: Split by percentage (e.g., 60-40)
4. **Share-based**: Split by shares (e.g., 2:1:1 ratio)
5. **Item-wise**: Split by items ordered (future)

### 5.3 Business Rules

1. **Group Rules**
   - Minimum 2 members, maximum 50 members
   - Group name: 3-50 characters
   - Only admin can delete group
   - Group deletion requires all balances settled

2. **Expense Rules**
   - Amount: ₹1 to ₹1,00,000 per expense
   - Description: 3-100 characters (required)
   - Date: Cannot be future date
   - Split must equal 100% of expense
   - Receipt: Max 5MB, formats: JPG, PNG, PDF

3. **Settlement Rules**
   - Minimum settlement: ₹1
   - Payment via PhonePe UPI only
   - Settlement cannot exceed owed amount
   - Partial settlements allowed

4. **Notification Rules**
   - Max 1 reminder per person per 3 days
   - Notifications can be muted per group
   - Critical notifications (payments) cannot be muted

---

## 6. Non-Functional Requirements

### 6.1 Performance
- API response time: < 500ms (p95)
- Balance calculation: < 100ms
- Payment processing: < 3 seconds
- Support 10,000 concurrent users

### 6.2 Security
- End-to-end encryption for payment data
- JWT-based authentication
- Rate limiting: 100 requests/minute per user
- PCI-DSS compliance for payment handling
- Data retention: 7 years for financial records

### 6.3 Scalability
- Horizontal scaling for API servers
- Database sharding by user_id
- CDN for static assets
- Async processing for notifications

### 6.4 Reliability
- 99.9% uptime SLA
- Automated backups every 6 hours
- Disaster recovery: RPO < 1 hour, RTO < 4 hours
- Graceful degradation if payment service down

### 6.5 Usability
- Onboarding: < 2 minutes to create first split
- Accessibility: WCAG 2.1 Level AA compliance
- Multi-language: English, Hindi (Phase 1)
- Offline mode: View history, queue actions

---

## 7. Success Metrics & KPIs

### 7.1 Adoption Metrics
| Metric | Target | Measurement Period |
|--------|--------|-------------------|
| **Feature Adoption Rate** | 25% of target segment | 6 months |
| **Active Groups per User** | 2.5 groups | Monthly |
| **New Groups Created** | 500K/month | Monthly |

### 7.2 Engagement Metrics
| Metric | Target | Measurement Period |
|--------|--------|-------------------|
| **Avg Expenses per User** | 12/month | Monthly |
| **Daily Active Users (DAU)** | 5M | Daily |
| **Monthly Active Users (MAU)** | 15M | Monthly |
| **DAU/MAU Ratio** | 33% | Monthly |

### 7.3 Transaction Metrics
| Metric | Target | Measurement Period |
|--------|--------|-------------------|
| **Total Split Transactions** | 150M/year | Annually |
| **Settlement Rate** | 80% within 7 days | Weekly |
| **Avg Settlement Amount** | ₹350 | Monthly |
| **Payment Success Rate** | 95% | Daily |

### 7.4 Business Impact
| Metric | Target | Measurement Period |
|--------|--------|-------------------|
| **Transaction Volume** | ₹5000 Cr/year | Annually |
| **Support Ticket Reduction** | 30% decrease | Quarterly |
| **User Retention (30-day)** | 60% | Monthly |
| **Net Promoter Score (NPS)** | > 50 | Quarterly |

### 7.5 Operational Metrics
| Metric | Target | Measurement Period |
|--------|--------|-------------------|
| **API Uptime** | 99.9% | Monthly |
| **Avg Response Time** | < 500ms | Daily |
| **Error Rate** | < 0.1% | Daily |
| **Payment Processing Time** | < 3s | Daily |

---

## 8. User Journey Map

### 8.1 First-Time User Journey

```
Step 1: Discovery
├─ User sees "Split Bill" in PhonePe home
├─ Clicks to explore
└─ Views onboarding carousel (3 screens)

Step 2: Group Creation
├─ Taps "Create Group"
├─ Enters group name: "Roommates"
├─ Adds 3 members via phone number
└─ Group created (15 seconds)

Step 3: First Expense
├─ Taps "Add Expense"
├─ Enters: ₹1200, "Dinner at Barbeque Nation"
├─ Selects "Equal Split" among 4 people
├─ Taps "Split"
└─ Expense added (10 seconds)

Step 4: View Balance
├─ Sees "3 people owe you ₹300 each"
├─ Green indicator shows ₹900 total owed
└─ Feels satisfied with clarity

Step 5: Receive Payment
├─ Rohan taps "Pay ₹300"
├─ PhonePe UPI payment flow
├─ Payment successful
├─ Balance updates to ₹600 owed
└─ Notification: "Rohan paid you ₹300"

Total Time: < 2 minutes
```

### 8.2 Returning User Journey

```
Daily Use:
├─ Opens PhonePe
├─ Sees notification: "Priya added ₹500 expense"
├─ Taps notification → Views expense details
├─ Sees "You owe Priya ₹125"
├─ Taps "Pay Now"
├─ Confirms UPI payment
└─ Balance settled (< 30 seconds)
```

---

## 9. Out of Scope (Future Phases)

### Phase 2 Features
- Receipt OCR and auto-expense creation
- AI-powered expense categorization
- Spending analytics and insights
- Budget tracking per group
- Recurring expense automation

### Phase 3 Features
- Multi-currency support for international trips
- Integration with food delivery apps (Swiggy, Zomato)
- Bill splitting at merchant checkout
- Expense approval workflow for large groups
- Web dashboard for desktop users

---

## 10. Dependencies & Assumptions

### 10.1 Dependencies
- PhonePe UPI payment infrastructure
- Push notification service (FCM/APNS)
- SMS gateway for OTP
- Cloud storage for receipt images
- MongoDB database cluster

### 10.2 Assumptions
- Users have PhonePe app installed
- Users have active UPI accounts
- Stable internet connectivity for real-time updates
- Users trust PhonePe with financial data
- Target users are comfortable with digital payments

---

## 11. Risks & Mitigation

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| **Low Adoption** | High | Medium | Aggressive in-app promotion, referral incentives |
| **Payment Failures** | High | Low | Retry mechanism, fallback to manual UPI |
| **Privacy Concerns** | Medium | Low | Clear privacy policy, data encryption |
| **Competitor Launch** | Medium | Medium | Fast iteration, unique features (optimization) |
| **Technical Debt** | Medium | High | Code reviews, refactoring sprints |

---

## 12. Launch Plan

### 12.1 Beta Launch (Month 1-2)
- **Audience**: 10,000 college students in Bangalore
- **Goal**: Validate core flows, gather feedback
- **Success Criteria**: 60% weekly active users, NPS > 40

### 12.2 Phased Rollout (Month 3-4)
- **Week 1**: 5% of target segment (3M users)
- **Week 2**: 25% rollout (15M users)
- **Week 3**: 50% rollout (30M users)
- **Week 4**: 100% rollout (60M users)

### 12.3 Marketing Strategy
- In-app banners and notifications
- Influencer partnerships (college YouTubers)
- Referral program: ₹50 cashback for both users
- Campus ambassador program

---

## 13. Appendix

### 13.1 Competitive Analysis
- **Splitwise**: 10M+ downloads, no payment integration
- **Google Pay**: Split feature limited to single transactions
- **Paytm**: Basic split, poor UX
- **WhatsApp**: Manual, no structured tracking

### 13.2 User Research Summary
- Surveyed 500 college students and young professionals
- 78% use multiple apps for expense tracking and payment
- 65% face disputes due to manual tracking
- 82% willing to switch to integrated solution

### 13.3 Technical Feasibility
- Estimated development: 3 months (2 backend, 2 frontend, 1 testing)
- Team size: 5 engineers, 1 designer, 1 PM, 1 QA
- Infrastructure cost: ₹5L/month at scale

---

**Document Approval**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Product Manager | Kiran Rathod | _________ | _____ |
| Engineering Lead | _________ | _________ | _____ |
| Design Lead | _________ | _________ | _____ |
| Business Head | _________ | _________ | _____ |

---

**Revision History**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Jan 2025 | Kiran Rathod | Initial draft |
