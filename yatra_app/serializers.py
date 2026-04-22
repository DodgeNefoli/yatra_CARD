from rest_framework import serializers
from .models import User, Bus, Route, Trip, Transaction


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'passenger_id', 'name', 'email', 'phone', 'category', 'wallet_balance', 'created_at']
        read_only_fields = ['id', 'wallet_balance', 'created_at']


class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = ['id', 'route_id', 'name', 'base_fare', 'rate_per_km']


class BusSerializer(serializers.ModelSerializer):
    route = RouteSerializer(read_only=True)
    route_id = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Bus
        fields = ['id', 'bus_id', 'route', 'route_id', 'driver_name', 'driver_phone', 'capacity']


class TripSerializer(serializers.ModelSerializer):
    passenger_id = serializers.CharField(write_only=True)
    bus_id = serializers.CharField(write_only=True)
    
    class Meta:
        model = Trip
        fields = ['trip_id', 'passenger_id', 'bus_id', 'distance', 'base_fare', 
                 'discount_percentage', 'final_fare', 'timestamp']
        read_only_fields = ['trip_id', 'base_fare', 'discount_percentage', 'final_fare', 'timestamp']


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['transaction_id', 'user', 'amount', 'transaction_type', 'description', 'timestamp']
        read_only_fields = ['transaction_id', 'timestamp']


class TripResponseSerializer(serializers.Serializer):
    """Response for trip recording"""
    trip_id = serializers.UUIDField()
    fare = serializers.DecimalField(max_digits=10, decimal_places=2)
    discount = serializers.DecimalField(max_digits=5, decimal_places=2)
    updated_balance = serializers.DecimalField(max_digits=10, decimal_places=2)
    message = serializers.CharField()
