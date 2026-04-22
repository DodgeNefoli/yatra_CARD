# YatraCard API Examples

## Complete Example: Recording a Trip

### Step 1: Setup Initial Data

**Create a Route:**
```bash
curl -X POST http://localhost:8000/api/routes/ \
  -H "Content-Type: application/json" \
  -d '{
    "route_id": "RT001",
    "name": "Kathmandu to Bhaktapur",
    "base_fare": 24,
    "rate_per_km": 0.50
  }'
```

**Create a Bus:**
```bash
curl -X POST http://localhost:8000/api/buses/ \
  -H "Content-Type: application/json" \
  -d '{
    "bus_id": "BUS001",
    "route_id": "RT001",
    "driver_name": "Ravi Sharma",
    "driver_phone": "9841234567",
    "capacity": 50
  }'
```

**Create a User:**
```bash
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "PAX001",
    "name": "Rajesh Kumar",
    "email": "rajesh@example.com",
    "phone": "9841000001",
    "category": "student",
    "wallet_balance": 500
  }'
```

### Step 2: Record a Trip

**POST Request:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "PAX001",
    "bus_id": "BUS001",
    "distance": 5.5
  }'
```

**Response (201 Created):**
```json
{
    "trip_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "fare": 20.0625,
    "discount": 25.0,
    "updated_balance": 479.9375,
    "message": "Trip recorded successfully. You were charged NRs. 20.0625"
}
```

### Step 3: Check Updated Balance

```bash
curl http://localhost:8000/api/users/PAX001/balance/
```

**Response:**
```json
{
    "passenger_id": "PAX001",
    "name": "Rajesh Kumar",
    "balance": 479.9375,
    "category": "student"
}
```

### Step 4: View Trip History

```bash
curl "http://localhost:8000/api/trips/user_trips/?passenger_id=PAX001"
```

**Response:**
```json
[
    {
        "trip_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        "passenger_id": "PAX001",
        "bus_id": "BUS001",
        "distance": 5.5,
        "base_fare": 26.75,
        "discount_percentage": 25.0,
        "final_fare": 20.0625,
        "timestamp": "2026-04-22T10:30:45.123456Z"
    }
]
```

### Step 5: View Transaction Ledger

```bash
curl "http://localhost:8000/api/transactions/user_transactions/?passenger_id=PAX001"
```

**Response:**
```json
[
    {
        "transaction_id": "xyz789abc-def0-1234-5678-ghijklmnopqr",
        "user": 1,
        "amount": 20.0625,
        "transaction_type": "debit",
        "description": "Trip fare - BUS001 (RT001)",
        "timestamp": "2026-04-22T10:30:45.123456Z"
    }
]
```

---

## Error Scenarios

### Invalid Passenger ID
**Request:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "NONEXIST",
    "bus_id": "BUS001",
    "distance": 5.5
  }'
```

**Response (404 Not Found):**
```json
{
    "error": "User with passenger_id NONEXIST not found"
}
```

### Insufficient Balance
**Request:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "PAX001",
    "bus_id": "BUS001",
    "distance": 100
  }'
```

**Response (400 Bad Request):**
```json
{
    "error": "Insufficient balance. Required: 74.5, Available: 479.9375"
}
```

### Missing Required Fields
**Request:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": "PAX001"
  }'
```

**Response (400 Bad Request):**
```json
{
    "error": "Missing required fields: passenger_id, bus_id, distance"
}
```

---

## Multiple Trips Example

User takes 3 trips:

**Trip 1:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id": "PAX001", "bus_id": "BUS001", "distance": 5.5}'
```
- Balance after: 479.94

**Trip 2:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id": "PAX001", "bus_id": "BUS001", "distance": 3.0}'
```
- Balance after: 461.18

**Trip 3:**
```bash
curl -X POST http://localhost:8000/api/v1/trips/record/ \
  -H "Content-Type: application/json" \
  -d '{"passenger_id": "PAX001", "bus_id": "BUS001", "distance": 2.5}'
```
- Balance after: 444.96

**Check Full History:**
```bash
curl "http://localhost:8000/api/trips/user_trips/?passenger_id=PAX001"
```

Returns all 3 trips with timestamps.

---

## Admin Panel

Access Django admin at: `http://localhost:8000/admin/`

Default login: Create superuser first
```bash
python manage.py createsuperuser
```

Admin features:
- View all users, routes, buses
- View trip history
- View complete transaction ledger
- Search and filter capabilities
- Edit user wallet balance (for testing)
