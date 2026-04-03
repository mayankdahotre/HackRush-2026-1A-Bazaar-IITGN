from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_root, name='api-root'),
    path('health/', views.health_check, name='health-check'),
    path('items/', views.get_items, name='get-items'),
    path('items/<int:pk>/', views.get_item_detail, name='item-detail'),
]