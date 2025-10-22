from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Animal, Production, Sale, UserProfile

# Register your models here.

# Inline admin for UserProfile
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'
    fields = ['user_type', 'phone_number', 'address']


# Extended User Admin
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = ['username', 'email', 'first_name', 'last_name', 'get_user_type', 'is_staff']
    list_filter = BaseUserAdmin.list_filter + ('profile__user_type',)
    
    def get_user_type(self, obj):
        return obj.profile.get_user_type_display() if hasattr(obj, 'profile') else 'N/A'
    get_user_type.short_description = 'User Type'


# Unregister the original User admin and register our custom one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'user_type', 'phone_number', 'created_at']
    list_filter = ['user_type', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone_number']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ['tag_number', 'name', 'category', 'breed', 'gender', 'status', 'weight', 'registration_date']
    list_filter = ['category', 'gender', 'status', 'registration_date']
    search_fields = ['tag_number', 'name', 'breed']
    readonly_fields = ['registration_date', 'last_updated']
    date_hierarchy = 'registration_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('tag_number', 'name', 'category', 'breed', 'gender', 'date_of_birth', 'color', 'weight')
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
    list_display = ['animal', 'production_type', 'quantity', 'unit', 'production_date', 'quality_grade', 'recorded_by']
    list_filter = ['production_type', 'production_date', 'quality_grade']
    search_fields = ['animal__tag_number', 'animal__name']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'production_date'
    
    fieldsets = (
        ('Production Details', {
            'fields': ('animal', 'production_type', 'quantity', 'unit', 'production_date', 'quality_grade', 'notes')
        }),
        ('Record Keeping', {
            'fields': ('recorded_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['animal', 'buyer_name', 'sale_date', 'sale_price', 'payment_status', 'status', 'recorded_by']
    list_filter = ['status', 'payment_status', 'sale_date']
    search_fields = ['animal__tag_number', 'buyer_name', 'buyer_contact']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'sale_date'
    
    fieldsets = (
        ('Animal Information', {
            'fields': ('animal',)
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
