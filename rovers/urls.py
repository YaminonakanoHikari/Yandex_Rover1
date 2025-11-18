from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rovers/', views.rover_list, name='rover_list'),
    path('rovers/add/', views.rover_add, name='rover_add'),
    path('rovers/<int:pk>/', views.rover_detail, name='rover_detail'),
]
