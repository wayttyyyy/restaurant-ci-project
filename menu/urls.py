from django.urls import path
from .views import restaurant_menu_view

urlpatterns = [
    path('menu/', restaurant_menu_view, name='menu_home'),
]