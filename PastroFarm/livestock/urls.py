from django.urls import path
from . import views

app_name = 'livestock'

urlpatterns = [
    # Home page (public)
    path('', views.home, name='home'),
    
    # Dashboards (protected)
    path('dashboard/', views.dashboard, name='dashboard'),
    path('vendor-dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    
    # Animals
    path('animals/', views.animal_list, name='animal_list'),
    path('animals/create/', views.animal_create, name='animal_create'),
    path('animals/<int:pk>/', views.animal_detail, name='animal_detail'),
    path('animals/<int:pk>/edit/', views.animal_edit, name='animal_edit'),
    path('animals/<int:pk>/delete/', views.animal_delete, name='animal_delete'),
    
    # Production
    path('production/', views.production_list, name='production_list'),
    path('production/<int:pk>/', views.production_detail, name='production_detail'),
    
    # Sales
    path('sales/', views.sale_list, name='sale_list'),
    path('sales/<int:pk>/', views.sale_detail, name='sale_detail'),
]
