from django.urls import path
from . import views

app_name = 'poultry'

urlpatterns = [
    # Birds
    path('birds/', views.bird_list, name='bird_list'),
    path('birds/create/', views.bird_create, name='bird_create'),
    path('birds/<int:pk>/', views.bird_detail, name='bird_detail'),
    path('birds/<int:pk>/edit/', views.bird_edit, name='bird_edit'),
    path('birds/<int:pk>/delete/', views.bird_delete, name='bird_delete'),
    
    # Production
    path('production/', views.production_list, name='production_list'),
    path('production/<int:pk>/', views.production_detail, name='production_detail'),
    
    # Sales
    path('sales/', views.sale_list, name='sale_list'),
    path('sales/<int:pk>/', views.sale_detail, name='sale_detail'),
]
