from django.contrib import admin
from .models import Fish, Production, Sale

# Register your models here.

@admin.register(Fish)
class FishAdmin(admin.ModelAdmin):
    list_display = ['tag_number', 'category', 'species', 'quantity', 'status', 'tank_pond_number']
    list_filter = ['category', 'status', 'water_type']
    search_fields = ['tag_number', 'species', 'tank_pond_number']
    
@admin.register(Production)
class ProductionAdmin(admin.ModelAdmin):
    list_display = ['fish', 'production_type', 'quantity', 'weight', 'production_date']
    list_filter = ['production_type', 'production_date']
    
@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['fish', 'quantity', 'weight', 'total_amount', 'buyer_name', 'sale_date', 'payment_status']
    list_filter = ['payment_status', 'sale_date']
    search_fields = ['buyer_name', 'fish__tag_number']
