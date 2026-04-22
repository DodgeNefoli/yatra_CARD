from decimal import Decimal
from django.db import transaction
from .models import User, Bus, Trip, Transaction


class FareCalculationService:
    """Service to calculate fare based on distance and route"""
    
    # Fare table based on distance
    FARE_TABLE = {
        5: Decimal('24.00'),
        10: Decimal('33.00'),
        15: Decimal('39.00'),
        20: Decimal('44.00'),
        float('inf'): Decimal('50.00'),
    }
    
    # Discount table based on category
    DISCOUNT_TABLE = {
        'student': Decimal('25.00'),      # 25% discount
        'regular': Decimal('0.00'),        # No discount
        'senior': Decimal('50.00'),        # 50% discount (configurable)
    }
    
    @staticmethod
    def calculate_fare(distance, base_fare, rate_per_km):
        """
        Calculate fare using formula: base_fare + (rate_per_km * distance)
        
        Args:
            distance: Distance traveled in KM
            base_fare: Base fare for the route
            rate_per_km: Rate per kilometer
        
        Returns:
            Calculated fare
        """
        distance = Decimal(str(distance))
        base_fare = Decimal(str(base_fare))
        rate_per_km = Decimal(str(rate_per_km))
        
        fare = base_fare + (rate_per_km * distance)
        return fare
    
    @staticmethod
    def get_discount_percentage(category):
        """Get discount percentage for user category"""
        return FareCalculationService.DISCOUNT_TABLE.get(category, Decimal('0.00'))
    
    @staticmethod
    def apply_discount(fare, discount_percentage):
        """Apply discount to fare"""
        fare = Decimal(str(fare))
        discount_percentage = Decimal(str(discount_percentage))
        
        discount_amount = fare * (discount_percentage / Decimal('100'))
        final_fare = fare - discount_amount
        
        return final_fare, discount_amount


class TripService:
    """Service to handle trip recording and balance updates"""
    
    @staticmethod
    @transaction.atomic
    def record_trip(passenger_id, bus_id, distance):
        """
        Record a trip when QR is scanned
        
        Steps:
        1. Verify user exists
        2. Verify bus exists
        3. Calculate fare
        4. Apply discount
        5. Deduct from wallet (if sufficient balance)
        6. Create trip record
        7. Create transaction record
        8. Return response
        
        Args:
            passenger_id: User's passenger ID
            bus_id: Bus ID
            distance: Distance traveled
        
        Returns:
            dict: Trip response with fare and updated balance
        
        Raises:
            User.DoesNotExist: If user not found
            Bus.DoesNotExist: If bus not found
            ValueError: If insufficient balance
        """
        
        # Step 1: Get user
        user = User.objects.get(passenger_id=passenger_id)
        
        # Step 2: Get bus with route
        bus = Bus.objects.select_related('route').get(bus_id=bus_id)
        route = bus.route
        
        # Step 3: Calculate base fare
        base_fare = FareCalculationService.calculate_fare(
            distance, 
            route.base_fare,
            route.rate_per_km
        )
        
        # Step 4: Apply discount
        discount_percentage = FareCalculationService.get_discount_percentage(user.category)
        final_fare, discount_amount = FareCalculationService.apply_discount(base_fare, discount_percentage)
        
        # Step 5: Check sufficient balance
        if user.wallet_balance < final_fare:
            raise ValueError(f"Insufficient balance. Required: {final_fare}, Available: {user.wallet_balance}")
        
        # Step 6: Deduct fare from wallet
        user.wallet_balance -= final_fare
        user.save()
        
        # Step 7: Create trip record
        trip = Trip.objects.create(
            user=user,
            bus=bus,
            distance=distance,
            base_fare=base_fare,
            discount_percentage=discount_percentage,
            final_fare=final_fare
        )
        
        # Step 8: Create transaction record (ledger)
        Transaction.objects.create(
            user=user,
            trip=trip,
            amount=final_fare,
            transaction_type='debit',
            description=f"Trip fare - {bus.bus_id} ({route.route_id})"
        )
        
        return {
            'trip_id': trip.trip_id,
            'fare': final_fare,
            'discount': discount_percentage,
            'updated_balance': user.wallet_balance,
            'message': f"Trip recorded successfully. You were charged NRs. {final_fare}"
        }
    
    @staticmethod
    def get_user_balance(passenger_id):
        """Get current wallet balance for a user"""
        user = User.objects.get(passenger_id=passenger_id)
        return user.wallet_balance
    
    @staticmethod
    def get_user_trips(passenger_id, limit=10):
        """Get recent trips for a user"""
        trips = Trip.objects.filter(user__passenger_id=passenger_id).order_by('-timestamp')[:limit]
        return trips
