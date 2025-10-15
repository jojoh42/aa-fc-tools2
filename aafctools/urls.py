"""App URLs"""

# Django
from django.urls import path

# AA Example App
from aafctools import views

app_name: str = "aa-fc-tools"

urlpatterns = [
    path("", views.index, name="index"),
]
