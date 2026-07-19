from django.urls import path

from .views import HealthView, CalculateEstimateView

urlpatterns = [
    path('health/', HealthView.as_view(), name='api_health'),
    path('estimate/', CalculateEstimateView.as_view(), name='api_estimate'),
]

