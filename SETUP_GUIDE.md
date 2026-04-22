# YatraCard - Smart Transportation Card Backend

## Project Overview
YatraCard is a Django-based digital wallet system for public transportation. Users scan QR codes when boarding buses, fares are automatically calculated and deducted from their wallet.

---

## Quick Start Guide

### 1. **Setup Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 3. **Database Setup**

#### Option A: PostgreSQL (Production)
```bash
# Create database
createdb yatra_db

# Update DB credentials in yatra_project/settings.py
```

#### Option B: SQLite (Development - easier for demo)
```bash
# Uncomment SQLite section in yatra_project/settings.py
```

### 4. **Run Migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. **Create Sample Data**
```bash
python manage.py shell
```

Then run this Python code:
```python
from yatra_app.models import User, Route, Bus

# Create routes
r1 = Route.objects.create(route_id='RT001', name='Kathmandu to Bhaktapur', base_fare=24, rate_per_km=0.50)
r2 = Route.objects.create(route_id='RT002', name='Kathmandu to Lalitpur', base_fare=20, rate_per_km=0.40)

# Create buses
Bus.objects.create(bus_id='BUS001', route=r1, driver_name='Ravi', driver_phone='9841234567', capacity=50)
Bus.objects.create(bus_id='BUS002', route=r2, driver_name='Sita', driver_phone='9841234568', capacity=45)

# Create users
User.objects.create(passenger_id='PAX001', name='John Doe', email='john@example.com', phone='9841000001', category='student', wallet_balance=1000)
User.objects.create(passenger_id='PAX002', name='Jane Smith', email='jane@example.com', phone='9841000002', category='regular', wallet_balance=500)
User.objects.create(passenger_id='PAX003', name='Ram Singh', email='ram@example.com', phone='9841000003', category='senior', wallet_balance=750)

print("Sample data created!")
exit()
```

### 6. **Run Development Server**
```bash
python manage.py runserver
```

Server runs at: `http://localhost:8000`

---

## API Endpoints

### **Main Trip Recording Endpoint** (Most Important)
**POST** `/api/v1/trips/record/`

**Request:**
```json
{
    "passenger_id": "PAX001",
    "bus_id": "BUS001",
    "distance": 5.5
}
```

**Response:**
```json
{
    "trip_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "fare": 18.0,
    "discount": 25.0,
    "updated_balance": 982.0,
    "message": "Trip recorded successfully. You were charged NRs. 18.0"
}
```

---

### User Management

**GET** `/api/users/` - List all users
**POST** `/api/users/` - Create new user
**GET** `/api/users/{id}/` - Get user details
**GET** `/api/users/{passenger_id}/balance/` - Get wallet balance

Example:
```bash
curl http://localhost:8000/api/users/PAX001/balance/
```

---

### Route Management

**GET** `/api/routes/` - List all routes
**POST** `/api/routes/` - Create new route

Example:
```bash
curl http://localhost:8000/api/routes/
```

---

### Bus Management

**GET** `/api/buses/` - List all buses
**POST** `/api/buses/` - Create new bus

Example:
```bash
curl http://localhost:8000/api/buses/
```

---

### Trip History

**GET** `/api/trips/user_trips/?passenger_id=PAX001` - Get user's trips

Example:
```bash
curl "http://localhost:8000/api/trips/user_trips/?passenger_id=PAX001"
```

---

### Transaction Ledger

**GET** `/api/transactions/user_transactions/?passenger_id=PAX001` - Get user's transactions

Example:
```bash
curl "http://localhost:8000/api/transactions/user_transactions/?passenger_id=PAX001"
```

---

## How the System Works

### Trip Recording Flow:
1. User scans QR code (provides `passenger_id`)
2. System gets bus info (bus_id)
3. Distance is recorded
4. **Fare Calculation**: `fare = base_fare + (rate_per_km × distance)`
5. **Discount Applied**: Based on user category
   - Student: 25% discount
   - Regular: 0% discount
   - Senior: 50% discount
6. **Wallet Deduction**: Final fare is deducted from user balance
7. **Records Created**:
   - Trip record (for history)
   - Transaction record (for ledger)
8. Response returned with updated balance

### Example Calculation:
- Route: RT001 (base_fare: 24, rate_per_km: 0.50)
- Distance: 5.5 KM
- Base Fare: 24 + (0.50 × 5.5) = 26.75
- User: Student (25% discount)
- Discount: 26.75 × 0.25 = 6.6875
- **Final Fare: 26.75 - 6.6875 = 20.0625 ≈ NRs. 20.06**

---

## Project Structure

```
yatra_CARD/
├── manage.py
├── requirements.txt
├── README.md
├── yatra_project/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
└── yatra_app/              # Main app with business logic
    ├── models.py           # Database models
    ├── views.py            # API endpoints
    ├── serializers.py      # DRF serializers
    ├── services.py         # Business logic
    ├── admin.py            # Django admin config
    ├── urls.py             # App URL routing
    └── apps.py
```

---

## Database Models

### User
- `passenger_id` - Unique identifier (for QR)
- `wallet_balance` - Current balance
- `category` - (student, regular, senior)

### Route
- `route_id` - Route identifier
- `base_fare` - Base fare for the route
- `rate_per_km` - Cost per kilometer

### Bus
- `bus_id` - Bus identifier
- `route` - Foreign key to Route
- `driver_name`, `driver_phone`

### Trip
- `trip_id` - Unique trip identifier
- `user`, `bus` - Foreign keys
- `distance` - Distance traveled
- `final_fare` - Amount charged

### Transaction (Ledger)
- `transaction_id` - Unique identifier
- `user` - Foreign key
- `amount`, `type` - (debit/credit)
- Description and timestamp

---

## Testing with cURL

### 1. Record a Trip
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id": "PAX001", "bus_id": "BUS001", "distance": 5.5}'
```

### 2. Check User Balance
```bash
curl http://localhost:8000/api/users/PAX001/balance/
```

### 3. Get Trip History
```bash
curl "http://localhost:8000/api/trips/user_trips/?passenger_id=PAX001"
```

### 4. Get Transaction Ledger
```bash
curl "http://localhost:8000/api/transactions/user_transactions/?passenger_id=PAX001"
```

---

## Key Features

✅ Clean, modular code structure
✅ Atomic database transactions (ensures data consistency)
✅ Service layer for business logic separation
✅ DRF serializers for data validation
✅ Comprehensive error handling
✅ Transaction ledger tracking
✅ Category-based discount system
✅ Django ORM (no raw SQL)
✅ Admin panel for management
✅ Production-ready design patterns

---

## Notes

- This is a **prototype for presentation** - not a full production system
- Use SQLite for easy testing
- PostgreSQL can be switched in if needed
- All monetary values use Decimal for precision
- Transactions use `@transaction.atomic` for consistency

---

## Future Enhancements

- Authentication & JWT tokens
- QR code generation endpoint
- Payment gateway integration
- Real-time balance updates
- Trip analytics dashboard
- Mobile app integration
