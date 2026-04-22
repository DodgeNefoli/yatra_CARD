from yatra_app.models import User, Route, Bus

print("Creating sample routes...")
r1 = Route.objects.create(
    route_id='RT001',
    name='Naikap to Tripureshor',
    base_fare=20,
    rate_per_km=0.80
)
print(f"✓ Created route: {r1} (5.7 km)")

r2 = Route.objects.create(
    route_id='RT002',
    name='Kathmandu (Baneshwor) to Bhaktapur',
    base_fare=24,
    rate_per_km=0.60
)
print(f"✓ Created route: {r2}")

r3 = Route.objects.create(
    route_id='RT003',
    name='Thamel to Pashupatinath',
    base_fare=18,
    rate_per_km=0.75
)
print(f"✓ Created route: {r3}")

r4 = Route.objects.create(
    route_id='RT004',
    name='Kathmandu to Lalitpur (Patan)',
    base_fare=16,
    rate_per_km=0.50
)
print(f"✓ Created route: {r4}")

r5 = Route.objects.create(
    route_id='RT005',
    name='Kathmandu Ring Road',
    base_fare=15,
    rate_per_km=0.40
)
print(f"✓ Created route: {r5}")

print("\nCreating sample buses...")
b1 = Bus.objects.create(
    bus_id='BUS001',
    route=r1,
    driver_name='Ravi Sharma',
    driver_phone='9841234567',
    capacity=50
)
print(f"✓ Created bus: {b1} (Naikap - Tripureshor)")

b2 = Bus.objects.create(
    bus_id='BUS002',
    route=r1,
    driver_name='Sita Kumari',
    driver_phone='9841234568',
    capacity=45
)
print(f"✓ Created bus: {b2} (Naikap - Tripureshor)")

b3 = Bus.objects.create(
    bus_id='BUS003',
    route=r2,
    driver_name='Ramesh Singh',
    driver_phone='9841234569',
    capacity=48
)
print(f"✓ Created bus: {b3} (Baneshwor - Bhaktapur)")

b4 = Bus.objects.create(
    bus_id='BUS004',
    route=r3,
    driver_name='Anuj Poudel',
    driver_phone='9841234570',
    capacity=50
)
print(f"✓ Created bus: {b4} (Thamel - Pashupatinath)")

b5 = Bus.objects.create(
    bus_id='BUS005',
    route=r4,
    driver_name='Deepak Neupane',
    driver_phone='9841234571',
    capacity=48
)
print(f"✓ Created bus: {b5} (Kathmandu - Patan)")

print("\nCreating sample users...")
u1 = User.objects.create(
    passenger_id='PAX001',
    name='Rajesh Sharma',
    email='rajesh@example.com',
    phone='9841000001',
    category='student',
    wallet_balance=1000
)
print(f"✓ Created user: {u1}")

u2 = User.objects.create(
    passenger_id='PAX002',
    name='Priya Shrestha',
    email='priya@example.com',
    phone='9841000002',
    category='regular',
    wallet_balance=500
)
print(f"✓ Created user: {u2}")

u3 = User.objects.create(
    passenger_id='PAX003',
    name='Ram Bahadur Singh',
    email='ram@example.com',
    phone='9841000003',
    category='senior',
    wallet_balance=750
)
print(f"✓ Created user: {u3}")

u4 = User.objects.create(
    passenger_id='PAX004',
    name='Anu Kumari Tamang',
    email='anu@example.com',
    phone='9841000004',
    category='student',
    wallet_balance=300
)
print(f"✓ Created user: {u4}")

u5 = User.objects.create(
    passenger_id='PAX005',
    name='Binod Pandey',
    email='binod@example.com',
    phone='9841000005',
    category='regular',
    wallet_balance=600
)
print(f"✓ Created user: {u5}")

print("\n" + "="*50)
print("✅ Sample data created successfully!")
print("="*50)
print("\nYou can now test the API:")
print("• Record a trip: POST /api/v1/trips/record/")
print("• Check balance: GET /api/users/PAX001/balance/")
print("• View trips: GET /api/trips/user_trips/?passenger_id=PAX001")
print("• View transactions: GET /api/transactions/user_transactions/?passenger_id=PAX001")
