from django.urls import path

from . import views

urlpatterns = [
    path('login/', views.login_view, name='accounts_login'),
    path('register/', views.register_view, name='accounts_register'),
    path('logout/', views.logout_view, name='accounts_logout'),
]


