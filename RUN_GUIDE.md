# YatraCard - Complete Running Guide

## 📍 PostgreSQL Database Location

Your PostgreSQL local database is **NOT a file**. It's a **service running on your computer**:

```
Connection: postgresql://postgres:kali@localhost:5432/test1
├── Host: localhost (your computer)
├── Port: 5432 (default PostgreSQL port)
├── Username: postgres
├── Password: kali
└── Database Name: test1
```

### Check if PostgreSQL is Running

```bash
# On Linux
sudo systemctl status postgresql

# Or try to connect
psql -U postgres -h localhost -d test1
```

---

## 🚀 Step-by-Step Setup

### Step 1: Verify Python & Virtual Environment

```bash
# Navigate to project
cd /home/dodgenefoli/yatra_CARD

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate
# Output should show: (venv) in your terminal
```

### Step 2: Install Dependencies

```bash
# Make sure venv is activated
pip install -r requirements.txt

# This installs:
# - Django==4.2.0
# - djangorestframework==3.14.0
# - psycopg2-binary==2.9.6 (PostgreSQL connector)
```

### Step 3: Create Database in PostgreSQL

```bash
# First, make sure PostgreSQL is running
# Then create the database

createdb -U postgres test1
```

Or using psql:
```bash
psql -U postgres

# In psql terminal:
CREATE DATABASE test1;
\q  # Exit psql
```

### Step 4: Run Django Migrations

```bash
# This creates all the database tables
python manage.py migrate

# Output should show:
# Running migrations...
# Applying contenttypes.0001_initial... OK
# Applying yatra_app.0001_initial... OK
# ... more migrations ...
```

### Step 5: Load Sample Data

```bash
# Load the routes, buses, and users from setup_data.py
python manage.py shell < setup_data.py

# Output should show:
# Creating sample routes...
# ✓ Created route: RT001 - Naikap to Tripureshor (5.7 km)
# ✓ Created route: RT002 - Kathmandu (Baneshwor) to Bhaktapur
# ... more data ...
# ✅ Sample data created successfully!
```

### Step 6: Start Django Development Server

```bash
# Make sure you're in the project directory
python manage.py runserver

# Output should show:
# Watching for file changes with StatReloader
# Starting development server at http://127.0.0.1:8000/
# Quit the server with CONTROL-C
```

Visit: **http://localhost:8000** ✅

---

## 🗺️ Where are the Routes Stored?

The routes are stored **in the PostgreSQL database** (file structure):

```
Your Computer's Database Server (localhost:5432)
└── Database: test1
    └── Table: yatra_app_route
        ├── RT001 | Naikap to Tripureshor | base_fare: 20
        ├── RT002 | Kathmandu (Baneshwor) to Bhaktapur | base_fare: 24
        ├── RT003 | Thamel to Pashupatinath | base_fare: 18
        ├── RT004 | Kathmandu to Lalitpur (Patan) | base_fare: 16
        └── RT005 | Kathmandu Ring Road | base_fare: 15
```

---

## ➕ How to Add More Routes

### Option 1: Via Django Admin Panel (Easiest)

```bash
# Create admin user
python manage.py createsuperuser
# Follow prompts to set username/password

# Visit: http://localhost:8000/admin/
# Login with your admin credentials
# Click "Routes" → "Add Route"
# Fill in:
#   - Route ID: RT006
#   - Name: Your Route Name
#   - Base Fare: 20
#   - Rate per KM: 0.50
# Click "Save"
```

### Option 2: Via API (REST)

```bash
curl -X POST http://localhost:8000/api/routes/ \
  -H "Content-Type: application/json" \
  -d '{
    "route_id": "RT006",
    "name": "Your Route Name",
    "base_fare": 20,
    "rate_per_km": 0.50
  }'
```

### Option 3: Via Django Shell

```bash
# Open Django shell
python manage.py shell

# Type these commands:
from yatra_app.models import Route

Route.objects.create(
    route_id='RT006',
    name='Your Route Name',
    base_fare=20,
    rate_per_km=0.50
)

print("Route created!")
exit()
```

### Option 4: Edit setup_data.py and Re-run

Add this to `setup_data.py` before the buses section:

```python
r6 = Route.objects.create(
    route_id='RT006',
    name='Dillibazar to Koteshwor',
    base_fare=22,
    rate_per_km=0.65
)
print(f"✓ Created route: {r6}")
```

Then run:
```bash
python manage.py shell < setup_data.py
```

---

## 🧪 Test the API

### 1. List All Routes

```bash
curl http://localhost:8000/api/routes/
```

Response:
```json
[
    {
        "id": 1,
        "route_id": "RT001",
        "name": "Naikap to Tripureshor",
        "base_fare": "20.00",
        "rate_per_km": "0.80"
    },
    ...
]
```

### 2. List All Buses

```bash
curl http://localhost:8000/api/buses/
```

### 3. List All Users

```bash
curl http://localhost:8000/api/users/
```

### 4. Record a Trip (Main Feature)

```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "PAX001",
    "bus_id": "BUS001",
    "distance": 5.7
  }'
```

Response:
```json
{
    "trip_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "fare": 18.42,
    "discount": 25.0,
    "updated_balance": 981.58,
    "message": "Trip recorded successfully. You were charged NRs. 18.42"
}
```

---

## 📊 Complete Directory Structure

```
/home/dodgenefoli/yatra_CARD/
│
├── venv/                          # Virtual environment (created by you)
│
├── yatra_project/                 # Django project settings
│   ├── settings.py               # Database config (PostgreSQL connection)
│   ├── urls.py                   # URL routing
│   └── wsgi.py
│
├── yatra_app/                     # Main app
│   ├── models.py                 # Database tables
│   ├── views.py                  # API endpoints
│   ├── serializers.py            # Request validation
│   ├── services.py               # Business logic
│   └── urls.py
│
├── manage.py                      # Django management command
├── requirements.txt               # Dependencies
├── setup_data.py                 # Sample data script
└── runs on port 8000
```

---

## 🔄 Connection Flow

```
Your Terminal
    ↓
Django Development Server (localhost:8000)
    ↓
Django App (yatra_app)
    ↓
PostgreSQL Driver (psycopg2)
    ↓
PostgreSQL Database Service (localhost:5432)
    ↓
Database: test1
    ├── Table: yatra_app_route
    ├── Table: yatra_app_bus
    ├── Table: yatra_app_user
    ├── Table: yatra_app_trip
    └── Table: yatra_app_transaction
```

---

## ⚡ Quick Commands Reference

```bash
# 1. Activate environment
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations (create tables)
python manage.py migrate

# 4. Load sample data
python manage.py shell < setup_data.py

# 5. Create admin user
python manage.py createsuperuser

# 6. Start server
python manage.py runserver

# 7. Access in browser
# http://localhost:8000          (API)
# http://localhost:8000/admin/   (Admin panel)
```

---

## ⚠️ Common Issues & Solutions

### Issue: "psycopg2: connection to server at 'localhost' failed"

**Solution:** PostgreSQL is not running
```bash
# Start PostgreSQL
sudo systemctl start postgresql

# Check status
sudo systemctl status postgresql
```

### Issue: "database 'test1' does not exist"

**Solution:** Create the database
```bash
createdb -U postgres test1
```

### Issue: "No such table: yatra_app_route"

**Solution:** Run migrations
```bash
python manage.py migrate
```

### Issue: "No matching query exists"

**Solution:** Create sample data
```bash
python manage.py shell < setup_data.py
```

---

## 📋 Database Viewing

### View data using Django Admin

```
1. Create superuser: python manage.py createsuperuser
2. Visit: http://localhost:8000/admin/
3. Login
4. View/edit Routes, Buses, Users, Trips, Transactions
```

### View data using psql

```bash
# Connect to database
psql -U postgres -d test1

# List tables
\dt

# View routes
SELECT * FROM yatra_app_route;

# View users
SELECT * FROM yatra_app_user;

# Exit
\q
```

### View data using API

```bash
# All routes
curl http://localhost:8000/api/routes/

# All buses
curl http://localhost:8000/api/buses/

# All users
curl http://localhost:8000/api/users/

# Specific user
curl http://localhost:8000/api/users/PAX001/
```

---

## ✅ Checklist Before Running

- [ ] PostgreSQL is running (`sudo systemctl status postgresql`)
- [ ] Database `test1` exists (`createdb test1`)
- [ ] Python 3.9+ installed (`python3 --version`)
- [ ] Virtual environment created (`python3 -m venv venv`)
- [ ] venv activated (`source venv/bin/activate`)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Migrations done (`python manage.py migrate`)
- [ ] Sample data loaded (`python manage.py shell < setup_data.py`)
- [ ] Django server running (`python manage.py runserver`)

---

## 🎯 Your Next Steps

1. **Start PostgreSQL:**
   ```bash
   sudo systemctl start postgresql
   ```

2. **Navigate to project:**
   ```bash
   cd /home/dodgenefoli/yatra_CARD
   ```

3. **Activate venv and run:**
   ```bash
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py shell < setup_data.py
   python manage.py runserver
   ```

4. **Visit:**
   - API: http://localhost:8000/api/routes/
   - Admin: http://localhost:8000/admin/ (after creating superuser)

---

**You're ready to test! 🚀**
