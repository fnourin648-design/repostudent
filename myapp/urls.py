
from django.urls import path
from .views import VehicleAPIView, VehicleDetailAPIView, StudentAPIView, StudentDetailAPIView

urlpatterns = [
    path('vehicle/', VehicleAPIView.as_view(), name='vehicle'),
    path('vehicle/<int:id>/', VehicleDetailAPIView.as_view(), name='vehicle-detail'),
    path('student/', StudentAPIView.as_view(), name='student'),
    path('student/<int:id>/', StudentDetailAPIView.as_view(), name='student-detail'),
]
