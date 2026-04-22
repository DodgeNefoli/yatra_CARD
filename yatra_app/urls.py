from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import (
    UserViewSet, RouteViewSet, BusViewSet, 
    TripRecordView, TripViewSet, TransactionViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'routes', RouteViewSet, basename='route')
router.register(r'buses', BusViewSet, basename='bus')
router.register(r'trips', TripViewSet, basename='trip')
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    # Main trip recording endpoint (MOST IMPORTANT)
    path('api/v1/trips/record/', TripRecordView.as_view(), name='record-trip'),
    
    # All other endpoints
    path('api/', include(router.urls)),
    # path('user/', views.user_list),
]
