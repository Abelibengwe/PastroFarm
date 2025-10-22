from django.urls import path
from . import views

app_name = 'aquatic'

urlpatterns = [
    path('', views.fish_list, name='fish_list'),
    path('fish/<int:pk>/', views.fish_detail, name='fish_detail'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
