You are a senior backend engineer. Build a clean, production-ready backend system for a smart transportation card project called **YatraCard** using **Django + Django ORM + PostgreSQL**.

## Project Overview

YatraCard is a digital wallet system for public transportation:

* Users scan a QR code when entering a bus
* The system calculates fare based on route and distance
* Fare is deducted from the user’s wallet
* All trips and transactions are recorded

---

## Technical Requirements

### Stack

* Backend: Django (not FastAPI)
* Database: PostgreSQL
* ORM: Django ORM (no raw SQL unless absolutely necessary)
* Architecture: Clean, modular, scalable

---

## Core Features

### 1. User System

* Unique `passenger_id` (used for QR)
* Wallet balance
* Category: student / regular / senior
* Discount logic based on category

### 2. Bus System

* Each bus has:

  * `bus_id`
  * Assigned route
  * Staff info

### 3. Route System

* `route_id`
* `base_fare`
* `rate_per_km`

### 4. Trip System

* Stores:

  * user
  * bus
  * distance traveled
  * calculated fare
  * timestamp

### 5. Transaction System (IMPORTANT)

* Ledger of all balance changes
* Fields:

  * user
  * amount
  * type (credit/debit)
  * timestamp

---

## Business Logic

When a QR is scanned:

1. Identify user using `passenger_id`
2. Get bus and route
3. Calculate fare:
   fare = base_fare + (rate_per_km × distance)
4. Apply discount:

   * student → 25% off
   * senior → configurable (optional)
5. Deduct fare from user balance
6. Create:

   * Trip record
   * Transaction record
7. Return updated balance and fare

---

## API Endpoints

Implement the following endpoints:

### Auth / User

* POST `/api/auth/register/`
* GET `/api/users/me/`

### QR

* GET `/api/qr/generate/`

### Trips (MOST IMPORTANT)

* POST `/api/v1/trips/record/`

  * Input: passenger_id, bus_id, distance
  * Output: fare, updated balance

---

## Code Requirements

* Provide:

  1. `models.py` (well-structured with relationships)
  2. `views.py` or `services.py` (clean business logic separation)
  3. `serializers.py` (if using DRF)
  4. `urls.py`
* Use best practices:

  * ForeignKey relationships
  * Model validation
  * Atomic transactions for balance updates
* Avoid fat views — use service layer if needed

---

## Additional Expectations

* Keep code clean and readable
* Use meaningful variable names
* Add brief comments for important logic
* Ensure system is scalable and maintainable
* Do NOT overcomplicate with unnecessary features

---

## Output Format

Return:

1. Folder structure
2. Full Django models
3. API implementation
4. Example request/response for trip recording

Focus on correctness, clarity, and production-level design.
