from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

class UserProfile(models.Model):
    """Extended user profile to distinguish between admin and vendor users"""
    
    USER_TYPE_CHOICES = [
        ('admin', 'Administrator'),
        ('vendor', 'Vendor'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='vendor')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
    
    def __str__(self):
        return f"{self.user.username} - {self.get_user_type_display()}"
    
    def is_admin(self):
        return self.user_type == 'admin'
    
    def is_vendor(self):
        return self.user_type == 'vendor'


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Automatically create a user profile when a new user is created"""
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save the user profile whenever the user is saved"""
    if hasattr(instance, 'profile'):
        instance.profile.save()


class Animal(models.Model):
    """Model for animal registration with subcategories: cow, sheep, goat"""
    
    ANIMAL_CATEGORY_CHOICES = [
        ('cow', 'Cow'),
        ('sheep', 'Sheep'),
        ('goat', 'Goat'),
    ]
    
    # Purpose/Subcategory choices for cows
    COW_PURPOSE_CHOICES = [
        ('dairy', 'Dairy (Milk Production)'),
        ('beef', 'Beef (Meat Production)'),
        ('dual', 'Dual Purpose (Milk & Meat)'),
    ]
    
    # Purpose/Subcategory choices for goats
    GOAT_PURPOSE_CHOICES = [
        ('dairy', 'Dairy Goat (Milk Production)'),
        ('meat', 'Meat Goat'),
        ('fiber', 'Fiber Goat (Mohair/Cashmere)'),
    ]
    
    # Purpose/Subcategory choices for sheep
    SHEEP_PURPOSE_CHOICES = [
        ('wool', 'Wool Sheep (Wool Production)'),
        ('meat', 'Meat Sheep'),
        ('dual', 'Dual Purpose (Wool & Meat)'),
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
    category = models.CharField(max_length=20, choices=ANIMAL_CATEGORY_CHOICES)
    purpose = models.CharField(max_length=20, choices=COW_PURPOSE_CHOICES, blank=True, null=True, 
                               help_text="Purpose for cows: Dairy, Beef, or Dual Purpose")
    breed = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    color = models.CharField(max_length=50, blank=True, null=True)
    weight = models.DecimalField(max_digits=6, decimal_places=2, help_text="Weight in kg")
    
    # Status and Health
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    health_status = models.TextField(blank=True, null=True)
    
    # Origin
    source = models.CharField(max_length=100, help_text="Where the animal was acquired from")
    acquisition_date = models.DateField(default=timezone.now)
    acquisition_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Record keeping
    registered_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='registered_animals')
    registration_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-registration_date']
        verbose_name = 'Animal'
        verbose_name_plural = 'Animals'
    
    def __str__(self):
        return f"{self.tag_number} - {self.get_category_display()} ({self.breed})"
    
    def age(self):
        """Calculate age of the animal"""
        from datetime import date
        today = date.today()
        age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return age


class Production(models.Model):
    """Model for tracking production (milk, wool, etc.)"""
    
    PRODUCTION_TYPE_CHOICES = [
        ('milk', 'Milk'),
        ('wool', 'Wool'),
        ('offspring', 'Offspring'),
        ('other', 'Other'),
    ]
    
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name='productions')
    production_type = models.CharField(max_length=20, choices=PRODUCTION_TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, help_text="Quantity produced")
    unit = models.CharField(max_length=20, help_text="e.g., liters, kg, pieces")
    production_date = models.DateField(default=timezone.now)
    quality_grade = models.CharField(max_length=50, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    # Record keeping
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='recorded_productions')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-production_date']
        verbose_name = 'Production Record'
        verbose_name_plural = 'Production Records'
    
    def __str__(self):
        return f"{self.animal.tag_number} - {self.get_production_type_display()} ({self.quantity} {self.unit})"


class Sale(models.Model):
    """Model for tracking animal sales"""
    
    SALE_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name='sales')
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
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='recorded_sales')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-sale_date']
        verbose_name = 'Sale'
        verbose_name_plural = 'Sales'
    
    def __str__(self):
        return f"Sale of {self.animal.tag_number} to {self.buyer_name} - ${self.sale_price}"
    
    def profit(self):
        """Calculate profit from the sale"""
        return self.sale_price - self.animal.acquisition_cost
