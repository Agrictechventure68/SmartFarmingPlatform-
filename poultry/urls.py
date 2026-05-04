from django.urls import path
from .views import poultry_list

urlpatterns = [
    path('', poultry_list),
]