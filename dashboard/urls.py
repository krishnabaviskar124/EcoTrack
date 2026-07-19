from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='dashboard_home'),
    path('advisor/', views.advisor, name='dashboard_advisor'),
]

