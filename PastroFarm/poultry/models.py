from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.

class Bird(models.Model):
    """Model for poultry bird registration with subcategories: chicken, duck, turkey, goose"""
    
    BIRD_CATEGORY_CHOICES = [
        ('chicken', 'Chicken'),
        ('duck', 'Duck'),
        ('turkey', 'Turkey'),
        ('goose', 'Goose'),
    ]
    
    # Purpose/Subcategory choices for chickens
    CHICKEN_PURPOSE_CHOICES = [
        ('layers', 'Layers (Egg Production)'),
        ('broilers', 'Broilers (Meat Production)'),
        ('dual', 'Dual Purpose (Eggs & Meat)'),
    ]
    
    # Purpose/Subcategory choices for ducks
    DUCK_PURPOSE_CHOICES = [
        ('layers', 'Layers (Egg Production)'),
        ('meat', 'Meat Duck'),
        ('dual', 'Dual Purpose (Eggs & Meat)'),
    ]
    
    # Purpose/Subcategory choices for turkeys
    TURKEY_PURPOSE_CHOICES = [
        ('meat', 'Meat Turkey'),
        ('breeding', 'Breeding Turkey'),
    ]
    
    # Purpose/Subcategory choices for geese
    GOOSE_PURPOSE_CHOICES = [
        ('meat', 'Meat Goose'),
        ('eggs', 'Egg Production'),
        ('down', 'Down/Feather Production'),
    ]
    
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('deceased', 'Deceased'),
        ('transferred', 'Transferred'),
    ]
    
    # Basic Information
    tag_number = models.CharField(max_length=50, unique=True, help_text="Unique identification tag")
    name = models.CharField(max_length=100, blank=True, null=True)
    category = models.CharField(max_length=20, choices=BIRD_CATEGORY_CHOICES)
    purpose = models.CharField(max_length=20, blank=True, null=True, 
                               help_text="Purpose varies by bird type")
    breed = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    color = models.CharField(max_length=50, blank=True, null=True)
    weight = models.DecimalField(max_digits=6, decimal_places=2, help_text="Weight in kg")
    
    # Status and Health
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    health_status = models.TextField(blank=True, null=True)
    
    # Origin
    source = models.CharField(max_length=100, help_text="Where the bird was acquired from")
    acquisition_date = models.DateField(default=timezone.now)
    acquisition_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Record keeping
    registered_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='registered_birds')
    registration_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-registration_date']
        verbose_name = 'Bird'
        verbose_name_plural = 'Birds'
    
    def __str__(self):
        return f"{self.tag_number} - {self.get_category_display()} ({self.breed})"
    
    def age(self):
        """Calculate age of the bird"""
        from datetime import date
        today = date.today()
        age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return age


class Production(models.Model):
    """Model for tracking poultry production (eggs, meat, etc.)"""
    
    PRODUCTION_TYPE_CHOICES = [
        ('eggs', 'Eggs'),
        ('meat', 'Meat'),
        ('feathers', 'Feathers'),
        ('offspring', 'Offspring'),
        ('other', 'Other'),
    ]
    
    bird = models.ForeignKey(Bird, on_delete=models.CASCADE, related_name='productions')
    production_type = models.CharField(max_length=20, choices=PRODUCTION_TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, help_text="Quantity produced")
    unit = models.CharField(max_length=20, help_text="e.g., pieces, kg, dozens")
    production_date = models.DateField(default=timezone.now)
    quality_grade = models.CharField(max_length=50, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    # Record keeping
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='recorded_bird_productions')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-production_date']
        verbose_name = 'Production Record'
        verbose_name_plural = 'Production Records'
    
    def __str__(self):
        return f"{self.bird.tag_number} - {self.get_production_type_display()} ({self.quantity} {self.unit})"


class Sale(models.Model):
    """Model for tracking poultry sales"""
    
    SALE_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    bird = models.ForeignKey(Bird, on_delete=models.CASCADE, related_name='sales')
    buyer_name = models.CharField(max_length=200)
    buyer_contact = models.CharField(max_length=100, blank=True, null=True)
    buyer_address = models.TextField(blank=True, null=True)
    
    # Sale Details
    sale_date = models.DateField(default=timezone.now)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    payment_status = models.CharField(max_length=20, choices=[
        ('paid', 'Paid'),
        ('partial', 'Partial'),
        ('pending', 'Pending'),
    ], default='pending')
    
    # Status
    status = models.CharField(max_length=20, choices=SALE_STATUS_CHOICES, default='pending')
    
    # Additional Information
    notes = models.TextField(blank=True, null=True)
    
    # Record keeping
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='recorded_bird_sales')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-sale_date']
        verbose_name = 'Sale'
        verbose_name_plural = 'Sales'
    
    def __str__(self):
        return f"Sale of {self.bird.tag_number} to {self.buyer_name} - ${self.sale_price}"
    
    def profit(self):
        """Calculate profit from the sale"""
        return self.sale_price - self.bird.acquisition_cost
