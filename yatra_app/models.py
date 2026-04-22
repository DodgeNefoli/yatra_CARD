from django.db import models
from django.utils import timezone
import uuid

# User Model
class User(models.Model):
    CATEGORY_CHOICES = (
        ('student', 'Student'),
        ('regular', 'Regular'),
        ('senior', 'Senior'),
    )
    
    passenger_id = models.CharField(max_length=50, unique=True)  # Used for QR code
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='regular')
    wallet_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.passenger_id})"


# Route Model
class Route(models.Model):
    route_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    base_fare = models.DecimalField(max_digits=10, decimal_places=2)
    rate_per_km = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['route_id']
    
    def __str__(self):
        return f"{self.route_id} - {self.name}"


# Bus Model
class Bus(models.Model):
    bus_id = models.CharField(max_length=50, unique=True)
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='buses')
    driver_name = models.CharField(max_length=100)
    driver_phone = models.CharField(max_length=15)
    capacity = models.IntegerField(default=50)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['bus_id']
    
    def __str__(self):
        return f"{self.bus_id} ({self.route.route_id})"


# Trip Model
class Trip(models.Model):
    trip_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trips')
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='trips')
    distance = models.DecimalField(max_digits=10, decimal_places=2)
    base_fare = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    final_fare = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"Trip {self.trip_id} - {self.user.passenger_id}"


# Transaction Model (Ledger)
class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('debit', 'Debit'),
        ('credit', 'Credit'),
    )
    
    transaction_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions')
    trip = models.OneToOneField(Trip, on_delete=models.SET_NULL, null=True, blank=True, related_name='transaction')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    description = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"Transaction {self.transaction_id} - {self.user.passenger_id}"
