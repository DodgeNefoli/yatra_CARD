# YatraCard Prototype - Project Structure & Summary

## 📁 Directory Structure

```
yatra_CARD/
│
├── manage.py                          # Django management command entry point
├── requirements.txt                   # Python dependencies (Django, DRF, PostgreSQL)
├── README.md                          # Original project requirements
├── SETUP_GUIDE.md                     # Complete setup instructions
├── API_EXAMPLES.md                    # cURL examples for all endpoints
│
├── yatra_project/                     # Django project settings
│   ├── __init__.py
│   ├── settings.py                    # Database, apps, DRF configuration
│   ├── urls.py                        # Main URL routing
│   └── wsgi.py                        # WSGI application
│
└── yatra_app/                         # Main Django app with business logic
    ├── __init__.py
    ├── models.py                      # Database models (User, Route, Bus, Trip, Transaction)
    ├── views.py                       # API endpoints and viewsets
    ├── serializers.py                 # DRF serializers
    ├── services.py                    # Business logic (fare calculation, trip recording)
    ├── urls.py                        # App URL routing
    ├── apps.py                        # App configuration
    └── admin.py                       # Django admin panel configuration
```

---

## 🎯 Core Components

### 1. **Models** (yatra_app/models.py)
- **User**: Passenger with unique ID, wallet, and category (student/regular/senior)
- **Route**: Bus route with base fare and rate per km
- **Bus**: Bus with assigned route and driver info
- **Trip**: Trip record with fare details and timestamp
- **Transaction**: Ledger entry for all balance changes

### 2. **Business Logic** (yatra_app/services.py)
- **FareCalculationService**: Calculates fare based on distance and applies discounts
- **TripService**: Main service to record trips, validate balance, update wallet

### 3. **API Endpoints** (yatra_app/views.py)
- `POST /api/v1/trips/record/` - **MAIN ENDPOINT** to record trips
- `GET/POST /api/users/` - User management
- `GET /api/users/{passenger_id}/balance/` - Check balance
- `GET/POST /api/routes/` - Route management
- `GET/POST /api/buses/` - Bus management
- `GET /api/trips/user_trips/` - Trip history
- `GET /api/transactions/user_transactions/` - Transaction ledger

### 4. **Serializers** (yatra_app/serializers.py)
- Request/response validation using Django REST Framework
- Input validation for trip recording

### 5. **URL Routing** (yatra_app/urls.py)
- RESTful routing with viewsets
- Main trip recording endpoint
- All CRUD endpoints for resources

---

## 🚀 Quick Start

### 1. Install & Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```

### 2. Create Sample Data
```bash
python manage.py shell
# Run the sample data script from SETUP_GUIDE.md
```

### 3. Run Server
```bash
python manage.py runserver
```

### 4. Test Trip Recording
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id": "PAX001", "bus_id": "BUS001", "distance": 5.5}'
```

---

## 📊 Fare Calculation Example

**Given:**
- Route: Kathmandu to Bhaktapur (base_fare: 24, rate_per_km: 0.50)
- Distance: 5.5 KM
- User: Student (25% discount)

**Calculation:**
1. Base Fare = 24 + (0.50 × 5.5) = **26.75**
2. Discount = 26.75 × 25% = **6.6875**
3. **Final Fare = 26.75 - 6.6875 = 20.0625**

---

## ✨ Key Features

✅ **Clean Architecture**
- Service layer for business logic
- Serializers for validation
- ViewSets for REST endpoints

✅ **Database Integrity**
- Atomic transactions for balance updates
- Foreign key relationships
- Proper data validation

✅ **Category-Based Discounts**
- Student: 25%
- Regular: 0%
- Senior: 50%

✅ **Complete Ledger**
- All transactions recorded
- Trip history tracking
- Balance audit trail

✅ **Production Ready**
- Error handling
- Proper HTTP status codes
- DRF best practices
- Django ORM (no raw SQL)

---

## 🔄 Trip Recording Flow

```
User scans QR (passenger_id)
         ↓
Verify user exists
         ↓
Get bus & route info
         ↓
Calculate fare (base_fare + rate_per_km × distance)
         ↓
Apply category discount (student/regular/senior)
         ↓
Check wallet balance
         ↓
Deduct from wallet (ATOMIC)
         ↓
Create Trip record
         ↓
Create Transaction record (ledger)
         ↓
Return response with updated balance
```

---

## 📝 Model Relationships

```
User (1) ─────────→ (∞) Trip
  │                     ↓
  │                   Bus
  │                     ↓
  │                   Route
  │
  └─────────→ (∞) Transaction
  
Trip (1) ─────────→ (1) Transaction
```

---

## 🗄️ Database Schema Summary

| Table | Columns |
|-------|---------|
| **User** | passenger_id (unique), name, email, phone, category, wallet_balance |
| **Route** | route_id (unique), name, base_fare, rate_per_km |
| **Bus** | bus_id (unique), route_id (FK), driver_name, driver_phone, capacity |
| **Trip** | trip_id (UUID), user_id (FK), bus_id (FK), distance, base_fare, discount_percentage, final_fare, timestamp |
| **Transaction** | transaction_id (UUID), user_id (FK), trip_id (FK), amount, transaction_type, description, timestamp |

---

## 📋 Discount Table

```
Category  | Discount Percentage
----------|---------------------
Student   | 25%
Regular   | 0%
Senior    | 50%
```

---

## 🛠️ Technology Stack

- **Backend**: Django 4.2
- **API Framework**: Django REST Framework 3.14
- **Database**: PostgreSQL (or SQLite for dev)
- **ORM**: Django ORM
- **Python**: 3.9+

---

## 📚 Documentation Files

1. **SETUP_GUIDE.md** - Complete installation and usage guide
2. **API_EXAMPLES.md** - cURL examples for all endpoints
3. **This file** - Project structure summary

---

## ⚙️ Configuration Notes

### Settings (yatra_project/settings.py)
- DEBUG = True (for development)
- Default: SQLite (can switch to PostgreSQL)
- DRF pagination: 20 items per page
- Admin interface enabled

### Admin Panel
Access at: `http://localhost:8000/admin/`
- User management
- Route/Bus management
- Trip history viewing
- Transaction ledger

---

## 🧪 Testing

### cURL Tests
See **API_EXAMPLES.md** for complete examples

Quick test:
```bash
# Create user
curl -X POST http://localhost:8000/api/users/ ...

# Record trip
curl -X POST http://localhost:8000/api/v1/trips/record/ ...

# Check balance
curl http://localhost:8000/api/users/PAX001/balance/
```

---

## 🎓 Learning Points from This Prototype

1. **Service Layer Pattern** - Separates business logic from views
2. **Atomic Transactions** - Ensures data consistency in financial operations
3. **DRF Best Practices** - Serializers, viewsets, and proper HTTP codes
4. **Discount System** - Category-based logic implementation
5. **Ledger Design** - Complete audit trail for compliance

---

## 📌 Important Notes

- This is a **prototype for presentation**, not production-ready for scale
- Demonstrates **clean architecture** and **best practices**
- Use **SQLite** for easy testing without PostgreSQL setup
- All monetary values use **Decimal** type for precision
- **No raw SQL** - purely Django ORM
- Includes **atomic transactions** for balance updates

---

## 🚦 What's Not Included (Future Work)

- Authentication (JWT, OAuth2)
- QR code generation API
- Payment gateway integration
- Real-time notifications
- Rate limiting
- API documentation (Swagger/OpenAPI)
- Unit tests
- Caching layer

---

**Ready to run! Follow SETUP_GUIDE.md to get started.**
