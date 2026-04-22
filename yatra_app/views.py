from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import User, Bus, Route, Trip, Transaction
from .serializers import (
    UserSerializer, BusSerializer, RouteSerializer, 
    TripSerializer, TransactionSerializer, TripResponseSerializer
)
from .services import TripService, FareCalculationService


class UserViewSet(viewsets.ModelViewSet):
    """User management endpoints"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'passenger_id'
    
    @action(detail=True, methods=['get'])
    def balance(self, request, passenger_id=None):
        """Get user's wallet balance"""
        try:
            user = self.get_object()
            return Response({
                'passenger_id': user.passenger_id,
                'name': user.name,
                'balance': user.wallet_balance,
                'category': user.category
            })
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)


class RouteViewSet(viewsets.ModelViewSet):
    """Route management endpoints"""
    queryset = Route.objects.all()
    serializer_class = RouteSerializer
    lookup_field = 'route_id'


class BusViewSet(viewsets.ModelViewSet):
    """Bus management endpoints"""
    queryset = Bus.objects.all()
    serializer_class = BusSerializer
    lookup_field = 'bus_id'
    
    def get_queryset(self):
        return Bus.objects.select_related('route')


class TripRecordView(APIView):
    """Main endpoint to record trips when QR is scanned"""
    
    def post(self, request):
        """
        Record a trip and deduct fare from user wallet
        
        Request:
        {
            "passenger_id": "PAX123",
            "bus_id": "BUS001",
            "distance": 5.5
        }
        """
        passenger_id = request.data.get('passenger_id')
        bus_id = request.data.get('bus_id')
        distance = request.data.get('distance')
        
        # Validation
        if not all([passenger_id, bus_id, distance]):
            return Response(
                {'error': 'Missing required fields: passenger_id, bus_id, distance'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            distance = float(distance)
            if distance <= 0:
                raise ValueError("Distance must be positive")
        except (ValueError, TypeError):
            return Response(
                {'error': 'Invalid distance value'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            result = TripService.record_trip(passenger_id, bus_id, distance)
            return Response(result, status=status.HTTP_201_CREATED)
        
        except User.DoesNotExist:
            return Response(
                {'error': f'User with passenger_id {passenger_id} not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        except Exception as e:
            if 'does not exist' in str(e):
                return Response(
                    {'error': f'Bus with bus_id {bus_id} not found'},
                    status=status.HTTP_404_NOT_FOUND
                )
            elif 'Insufficient balance' in str(e):
                return Response(
                    {'error': str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
            else:
                return Response(
                    {'error': 'An error occurred while recording trip'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )


class TripViewSet(viewsets.ReadOnlyModelViewSet):
    """Trip history endpoints (read-only)"""
    queryset = Trip.objects.all()
    serializer_class = TripSerializer
    
    def get_queryset(self):
        passenger_id = self.request.query_params.get('passenger_id')
        if passenger_id:
            return Trip.objects.filter(user__passenger_id=passenger_id).order_by('-timestamp')
        return Trip.objects.all().order_by('-timestamp')
    
    @action(detail=False, methods=['get'])
    def user_trips(self, request):
        """Get all trips for a specific user"""
        passenger_id = request.query_params.get('passenger_id')
        if not passenger_id:
            return Response(
                {'error': 'passenger_id query parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            trips = Trip.objects.filter(user__passenger_id=passenger_id).order_by('-timestamp')
            serializer = self.get_serializer(trips, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class TransactionViewSet(viewsets.ReadOnlyModelViewSet):
    """Transaction ledger endpoints (read-only)"""
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    
    def get_queryset(self):
        passenger_id = self.request.query_params.get('passenger_id')
        if passenger_id:
            return Transaction.objects.filter(user__passenger_id=passenger_id).order_by('-timestamp')
        return Transaction.objects.all().order_by('-timestamp')
    
    @action(detail=False, methods=['get'])
    def user_transactions(self, request):
        """Get all transactions for a specific user"""
        passenger_id = request.query_params.get('passenger_id')
        if not passenger_id:
            return Response(
                {'error': 'passenger_id query parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            transactions = Transaction.objects.filter(
                user__passenger_id=passenger_id
            ).order_by('-timestamp')
            serializer = self.get_serializer(transactions, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
