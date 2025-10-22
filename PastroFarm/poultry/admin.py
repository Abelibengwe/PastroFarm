from django.contrib import admin
from .models import Bird, Production, Sale

# Register your models here.

@admin.register(Bird)
class BirdAdmin(admin.ModelAdmin):
    list_display = ['tag_number', 'name', 'category', 'breed', 'gender', 'status', 'weight', 'registration_date']
    list_filter = ['category', 'gender', 'status', 'registration_date']
    search_fields = ['tag_number', 'name', 'breed']
    readonly_fields = ['registration_date', 'last_updated']
    date_hierarchy = 'registration_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('tag_number', 'name', 'category', 'purpose', 'breed', 'gender', 'date_of_birth', 'color', 'weight')
        }),
        ('Status & Health', {
            'fields': ('status', 'health_status')
        }),
        ('Origin', {
            'fields': ('source', 'acquisition_date', 'acquisition_cost')
        }),
        ('Record Keeping', {
            'fields': ('registered_by', 'registration_date', 'last_updated', 'notes'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Production)
class ProductionAdmin(admin.ModelAdmin):
    list_display = ['bird', 'production_type', 'quantity', 'unit', 'production_date', 'quality_grade', 'recorded_by']
    list_filter = ['production_type', 'production_date', 'quality_grade']
    search_fields = ['bird__tag_number', 'bird__name']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'production_date'
    
    fieldsets = (
        ('Production Details', {
            'fields': ('bird', 'production_type', 'quantity', 'unit', 'production_date', 'quality_grade', 'notes')
        }),
        ('Record Keeping', {
            'fields': ('recorded_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['bird', 'buyer_name', 'sale_date', 'sale_price', 'payment_status', 'status', 'recorded_by']
    list_filter = ['status', 'payment_status', 'sale_date']
    search_fields = ['bird__tag_number', 'buyer_name', 'buyer_contact']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'sale_date'
    
    fieldsets = (
        ('Bird Information', {
            'fields': ('bird',)
        }),
        ('Buyer Information', {
            'fields': ('buyer_name', 'buyer_contact', 'buyer_address')
        }),
        ('Sale Details', {
            'fields': ('sale_date', 'sale_price', 'payment_method', 'payment_status', 'status', 'notes')
        }),
        ('Record Keeping', {
            'fields': ('recorded_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
