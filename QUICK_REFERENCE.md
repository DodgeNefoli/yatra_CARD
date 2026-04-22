# YatraCard - Quick Reference Guide

## 📋 Installation (60 seconds)

```bash
# 1. Create virtual environment
python3 -m venv venv && source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Setup database
python manage.py migrate

# 4. Create sample data
python manage.py shell < setup_data.py

# 5. Run server
python manage.py runserver
```

Visit: `http://localhost:8000`

---

## 🎯 Main Endpoint (Most Important)

### Record a Trip
```bash
POST /api/v1/trips/record/
Content-Type: application/json

{
    "passenger_id": "PAX001",
    "bus_id": "BUS001",
    "distance": 5.5
}
```

**Success Response (201):**
```json
{
    "trip_id": "a1b2c3d4-...",
    "fare": 20.06,
    "discount": 25.0,
    "updated_balance": 479.94,
    "message": "Trip recorded successfully. You were charged NRs. 20.06"
}
```

---

## 👤 User Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/users/` | List all users |
| POST | `/api/users/` | Create new user |
| GET | `/api/users/{id}/` | Get user details |
| GET | `/api/users/{passenger_id}/balance/` | Check wallet balance |

**Create User Example:**
```bash
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "PAX005",
    "name": "Test User",
    "email": "test@example.com",
    "phone": "9841000005",
    "category": "regular",
    "wallet_balance": 1000
  }'
```

---

## 🛣️ Route Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/routes/` | List all routes |
| POST | `/api/routes/` | Create new route |
| GET | `/api/routes/{id}/` | Get route details |

---

## 🚍 Bus Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/buses/` | List all buses |
| POST | `/api/buses/` | Create new bus |
| GET | `/api/buses/{id}/` | Get bus details |

---

## 🚗 Trip History

**Get user's trips:**
```bash
GET /api/trips/user_trips/?passenger_id=PAX001
```

---

## 📊 Transaction Ledger

**Get user's transactions:**
```bash
GET /api/transactions/user_transactions/?passenger_id=PAX001
```

---

## 💰 Fare Calculation

### Formula
```
fare = base_fare + (rate_per_km × distance)
final_fare = fare - (fare × discount_percentage / 100)
```

### Example
- Route: base_fare=24, rate_per_km=0.50
- Distance: 5.5 km
- User: Student (25% discount)

```
Fare = 24 + (0.50 × 5.5) = 26.75
Discount = 26.75 × 0.25 = 6.6875
Final = 26.75 - 6.6875 = 20.0625
```

---

## 🏷️ Discount Categories

| Category | Discount | Example Fare |
|----------|----------|--------------|
| Student | 25% | 20.06 |
| Regular | 0% | 26.75 |
| Senior | 50% | 13.38 |

---

## 🗄️ Database Models

```
User
├── passenger_id (unique)
├── wallet_balance
├── category (student/regular/senior)
└── created_at

Route
├── route_id (unique)
├── base_fare
└── rate_per_km

Bus
├── bus_id (unique)
└── route (FK)

Trip
├── trip_id (UUID, unique)
├── user (FK)
├── bus (FK)
├── distance
└── final_fare

Transaction (Ledger)
├── transaction_id (UUID, unique)
├── user (FK)
├── amount
├── transaction_type (debit/credit)
└── timestamp
```

---

## 🔧 Common cURL Commands

**List all users:**
```bash
curl http://localhost:8000/api/users/
```

**Check balance:**
```bash
curl http://localhost:8000/api/users/PAX001/balance/
```

**Record trip:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id":"PAX001","bus_id":"BUS001","distance":5.5}'
```

**Get trip history:**
```bash
curl "http://localhost:8000/api/trips/user_trips/?passenger_id=PAX001"
```

**Get transactions:**
```bash
curl "http://localhost:8000/api/transactions/user_transactions/?passenger_id=PAX001"
```

---

## ⚠️ Error Codes

| Code | Scenario |
|------|----------|
| 201 | Trip recorded successfully |
| 400 | Missing fields / Insufficient balance / Invalid distance |
| 404 | User/Bus/Route not found |
| 500 | Server error |

---

## 📱 Sample Data Created

**Routes:**
- RT001: Kathmandu to Bhaktapur
- RT002: Kathmandu to Lalitpur
- RT003: Kathmandu Ring Road

**Buses:**
- BUS001, BUS002 (on RT001)
- BUS003 (on RT002)

**Users:**
- PAX001: John (Student) - Balance: 1000
- PAX002: Jane (Regular) - Balance: 500
- PAX003: Ram (Senior) - Balance: 750
- PAX004: Priya (Student) - Balance: 300

---

## 🛡️ Key Features

✅ Atomic transaction processing
✅ Automatic discount calculation
✅ Complete transaction ledger
✅ Trip history tracking
✅ Error validation & messaging
✅ RESTful API design
✅ Django ORM (no raw SQL)

---

## 📚 Project Files

| File | Purpose |
|------|---------|
| `SETUP_GUIDE.md` | Complete installation guide |
| `API_EXAMPLES.md` | Detailed API examples |
| `PROJECT_STRUCTURE.md` | Architecture & design |
| `setup.sh` | Auto setup script |
| `setup_data.py` | Sample data generator |
| `yatra_app/models.py` | Database models |
| `yatra_app/services.py` | Business logic |
| `yatra_app/views.py` | API endpoints |
| `yatra_app/serializers.py` | Request/response validation |

---

## 🎬 Quick Demo

```bash
# 1. Start server
python manage.py runserver

# 2. In another terminal, record a trip
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id":"PAX001","bus_id":"BUS001","distance":5.5}'

# 3. Check updated balance
curl http://localhost:8000/api/users/PAX001/balance/

# 4. View trip history
curl "http://localhost:8000/api/trips/user_trips/?passenger_id=PAX001"

# 5. View transaction ledger
curl "http://localhost:8000/api/transactions/user_transactions/?passenger_id=PAX001"
```

---

## 🎓 What You Learn

- Django project structure
- REST API design with DRF
- Database modeling
- Service layer pattern
- Atomic transactions
- Error handling
- Serializers for validation
- ViewSets for REST endpoints

---

**Perfect for presentations! Small, clean, and complete. 🚀**
