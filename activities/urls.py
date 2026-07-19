from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.add_activity, name="add_activity"),
    path("log/", views.activity_log, name="activity_log"),
    path("edit/<int:pk>/", views.edit_activity, name="edit_activity"),
    path("delete/<int:pk>/", views.delete_activity, name="delete_activity"),
]