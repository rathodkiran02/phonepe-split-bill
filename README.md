# PhonePe Split Bill Feature

[![GitHub](https://img.shields.io/badge/GitHub-rathodkiran02-blue)](https://github.com/rathodkiran02)
[![Python](https://img.shields.io/badge/Python-3.9+-green.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A production-ready group expense splitting feature designed for PhonePe, targeting college students and roommates.

## 📋 Table of Contents
- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Solution Approach](#solution-approach)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [API Documentation](#api-documentation)
- [Success Metrics](#success-metrics)
- [Project Structure](#project-structure)

## 🎯 Overview

This project implements a comprehensive split bill feature for PhonePe that enables users to easily split expenses with friends, roommates, and groups. The solution addresses the pain points of manual expense tracking and settlement among young adults.

**Target Audience:** College students (18-25) and young professionals (22-30) sharing living spaces

## 🔍 Problem Statement

### Current Pain Points
1. **Manual Tracking Overhead**: Users maintain expenses in notes/spreadsheets, leading to errors and disputes
2. **Settlement Friction**: Calculating who owes whom becomes complex with multiple transactions
3. **Trust Issues**: No transparent record of expenses causes conflicts among friends/roommates
4. **Payment Delays**: Lack of integrated payment system leads to delayed settlements
5. **Group Complexity**: Managing expenses across multiple groups (roommates, trip buddies, etc.) is cumbersome

### Market Opportunity
- **60M+ college students** in India (potential user base)
- **Average 15-20 shared expenses/month** per user
- **₹2000-5000 monthly** shared expenses per person
- **Competitor Gap**: Splitwise lacks integrated payments; Google Pay lacks expense tracking

## 💡 Solution Approach

### Core Philosophy
**"Split in seconds, settle instantly"** - Minimize friction from expense creation to settlement

### Key Differentiators
1. **Native Integration**: Seamless PhonePe payment integration
2. **Smart Splitting**: AI-powered expense categorization and split suggestions
3. **Instant Settlement**: One-tap payment from split notification
4. **Group Intelligence**: Automatic optimization of who owes whom
5. **Trust Layer**: Transparent audit trail with receipts

### User Flow
```
Create Group → Add Expense → Auto-Split → Get Notified → Pay Instantly → Auto-Settle
```

## ✨ Key Features

### MVP (Phase 1)
- ✅ Create and manage groups
- ✅ Add expenses with custom splits (equal/unequal/percentage)
- ✅ Real-time balance calculation
- ✅ Settlement optimization (minimize transactions)
- ✅ Payment integration with PhonePe
- ✅ Push notifications for new expenses
- ✅ Expense history and audit trail

### Phase 2 (Future)
- 📸 Receipt scanning with OCR
- 🤖 AI-powered expense categorization
- 📊 Spending analytics and insights
- 🔔 Smart reminders for pending settlements
- 💱 Multi-currency support
- 🎯 Recurring expense automation

## 🏗️ System Architecture

### High-Level Architecture
```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Mobile    │◄────►│   API        │◄────►│  Database   │
│   Client    │      │   Gateway    │      │  (MongoDB)  │
└─────────────┘      └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │  PhonePe     │
                     │  Payment API │
                     └──────────────┘
```

### Database Schema
See [docs/DATABASE_SCHEMA.md](docs/DATABASE_SCHEMA.md) for detailed schema design

### API Architecture
- **RESTful API** design with resource-based endpoints
- **JWT Authentication** for secure access
- **Rate Limiting** to prevent abuse
- **Idempotency** for payment operations

## 🛠️ Tech Stack

### Backend
- **Python 3.9+** - Core language
- **Flask** - Web framework
- **MongoDB** - NoSQL database for flexible schema
- **Redis** - Caching and session management
- **JWT** - Authentication

### DevOps
- **Docker** - Containerization
- **GitHub Actions** - CI/CD
- **AWS/GCP** - Cloud deployment

### Testing
- **pytest** - Unit and integration tests
- **Postman** - API testing

## 🚀 Getting Started

### Prerequisites
```bash
Python 3.9+
MongoDB 4.4+
Redis 6.0+
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/rathodkiran02/phonepe-split-bill.git
cd phonepe-split-bill
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Run the application**
```bash
python src/app.py
```

The API will be available at `http://localhost:5000`

### Running Tests
```bash
pytest tests/ -v --cov=src
```

## 📚 API Documentation

### Base URL
```
http://localhost:5000/api/v1
```

### Authentication
All endpoints (except registration/login) require JWT token:
```
Authorization: Bearer <token>
```

### Core Endpoints

#### Groups
- `POST /groups` - Create a new group
- `GET /groups` - List user's groups
- `GET /groups/{id}` - Get group details
- `POST /groups/{id}/members` - Add member to group

#### Expenses
- `POST /expenses` - Create new expense
- `GET /expenses` - List expenses (with filters)
- `GET /expenses/{id}` - Get expense details
- `PUT /expenses/{id}` - Update expense
- `DELETE /expenses/{id}` - Delete expense

#### Settlements
- `GET /groups/{id}/balances` - Get group balances
- `POST /settlements` - Record a settlement
- `GET /settlements/optimize/{groupId}` - Get optimized settlement plan

See [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) for complete API reference

## 📊 Success Metrics

### Primary KPIs
| Metric | Target | Measurement |
|--------|--------|-------------|
| **Adoption Rate** | 25% of PhonePe users in target segment | Monthly Active Users / Total Users |
| **Avg Transactions/User** | 12 splits/month | Total Splits / Active Users |
| **Settlement Rate** | 80% within 7 days | Settled Expenses / Total Expenses |
| **Support Ticket Reduction** | 30% decrease in payment disputes | Tickets (Before vs After) |

### Secondary KPIs
- **Time to Split**: < 30 seconds from expense to split creation
- **Payment Completion**: 70% instant settlements
- **User Retention**: 60% MAU/DAU ratio
- **NPS Score**: > 50

### Analytics Dashboard
See [docs/METRICS_DASHBOARD.md](docs/METRICS_DASHBOARD.md) for tracking implementation

## 📁 Project Structure

```
phonepe-split-bill/
├── docs/
│   ├── PRD.md                      # Product Requirements Document
│   ├── DATABASE_SCHEMA.md          # Database design
│   ├── API_DOCUMENTATION.md        # Complete API reference
│   ├── SYSTEM_DESIGN.md            # Architecture details
│   └── METRICS_DASHBOARD.md        # Success metrics tracking
├── src/
│   ├── api/
│   │   ├── groups.py               # Group management endpoints
│   │   ├── expenses.py             # Expense management endpoints
│   │   ├── settlements.py          # Settlement endpoints
│   │   └── auth.py                 # Authentication endpoints
│   ├── models/
│   │   ├── user.py                 # User model
│   │   ├── group.py                # Group model
│   │   ├── expense.py              # Expense model
│   │   └── settlement.py           # Settlement model
│   ├── services/
│   │   ├── split_calculator.py     # Split calculation logic
│   │   ├── settlement_optimizer.py # Settlement optimization algorithm
│   │   └── payment_service.py      # PhonePe integration
│   ├── utils/
│   │   ├── auth.py                 # JWT utilities
│   │   └── validators.py           # Input validation
│   ├── config.py                   # Configuration
│   └── app.py                      # Application entry point
├── tests/
│   ├── test_groups.py
│   ├── test_expenses.py
│   └── test_settlements.py
├── diagrams/
│   ├── architecture.png
│   └── user_flow.png
├── .env.example
├── .gitignore
├── requirements.txt
├── Dockerfile
└── README.md
```

## 🎯 Interview Talking Points

### Problem-Solving Approach
1. **User Research**: Identified pain points through surveys and competitor analysis
2. **Prioritization**: Used RICE framework to prioritize features
3. **Iterative Design**: MVP-first approach with clear phase gates
4. **Data-Driven**: Defined measurable success metrics upfront

### Technical Decisions
1. **MongoDB over SQL**: Flexible schema for evolving group structures
2. **Settlement Optimization**: Graph-based algorithm to minimize transactions
3. **Idempotent APIs**: Prevent duplicate charges in payment flows
4. **Event-Driven**: Async notifications for better UX

### Scale Considerations
- **Horizontal Scaling**: Stateless API design
- **Caching Strategy**: Redis for frequently accessed balances
- **Database Sharding**: By user_id for future scale
- **Rate Limiting**: Prevent abuse and ensure fair usage

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 👤 Author

**Kiran Rathod**
- GitHub: [@rathodkiran02](https://github.com/rathodkiran02)
- LinkedIn: [Connect with me](https://linkedin.com/in/rathodkiran02)

## 🙏 Acknowledgments

- PhonePe for inspiration
- Splitwise for UX patterns
- Open source community

---

**Note**: This is a portfolio project demonstrating product thinking, system design, and implementation skills. Not affiliated with PhonePe.
