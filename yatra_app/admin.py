from django.contrib import admin
from .models import User, Route, Bus, Trip, Transaction

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['passenger_id', 'name', 'category', 'wallet_balance', 'email']
    list_filter = ['category', 'created_at']
    search_fields = ['passenger_id', 'name', 'email']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ['route_id', 'name', 'base_fare', 'rate_per_km']
    search_fields = ['route_id', 'name']

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ['bus_id', 'route', 'driver_name', 'capacity']
    list_filter = ['route']
    search_fields = ['bus_id', 'driver_name']

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ['trip_id', 'user', 'bus', 'final_fare', 'timestamp']
    list_filter = ['timestamp', 'bus']
    search_fields = ['trip_id', 'user__passenger_id']
    readonly_fields = ['trip_id', 'timestamp']

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['transaction_id', 'user', 'amount', 'transaction_type', 'timestamp']
    list_filter = ['transaction_type', 'timestamp']
    search_fields = ['transaction_id', 'user__passenger_id']
    readonly_fields = ['transaction_id', 'timestamp']
