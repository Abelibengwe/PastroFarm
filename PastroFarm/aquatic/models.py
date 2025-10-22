from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.

class Fish(models.Model):
    """Model for aquatic fish registration with subcategories: tilapia, catfish, carp, trout"""
    
    FISH_CATEGORY_CHOICES = [
        ('tilapia', 'Tilapia'),
        ('catfish', 'Catfish'),
        ('carp', 'Carp'),
        ('trout', 'Trout'),
        ('salmon', 'Salmon'),
        ('bass', 'Bass'),
        ('other', 'Other'),
    ]
    
    # Purpose/Subcategory choices for tilapia
    TILAPIA_PURPOSE_CHOICES = [
        ('food', 'Food Production'),
        ('breeding', 'Breeding Stock'),
        ('fingerlings', 'Fingerling Production'),
    ]
    
    # Purpose/Subcategory choices for catfish
    CATFISH_PURPOSE_CHOICES = [
        ('food', 'Food Production'),
        ('breeding', 'Breeding Stock'),
        ('fingerlings', 'Fingerling Production'),
    ]
    
    # Purpose/Subcategory choices for carp
    CARP_PURPOSE_CHOICES = [
        ('food', 'Food Production'),
        ('breeding', 'Breeding Stock'),
        ('ornamental', 'Ornamental/Koi'),
    ]
    
    # Purpose/Subcategory choices for trout
    TROUT_PURPOSE_CHOICES = [
        ('food', 'Food Production'),
        ('breeding', 'Breeding Stock'),
        ('sport', 'Sport Fishing'),
    ]
    
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('unknown', 'Unknown'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('deceased', 'Deceased'),
        ('transferred', 'Transferred'),
        ('harvested', 'Harvested'),
    ]
    
    WATER_TYPE_CHOICES = [
        ('freshwater', 'Freshwater'),
        ('saltwater', 'Saltwater'),
        ('brackish', 'Brackish Water'),
    ]
    
    # Basic Information
    tag_number = models.CharField(max_length=50, unique=True, help_text="Unique identification tag or batch number")
    name = models.CharField(max_length=100, blank=True, null=True, help_text="Optional name or batch name")
    category = models.CharField(max_length=20, choices=FISH_CATEGORY_CHOICES)
    purpose = models.CharField(max_length=20, blank=True, null=True, 
                               help_text="Purpose varies by fish type")
    species = models.CharField(max_length=100, help_text="Specific species or strain")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='unknown')
    date_of_stocking = models.DateField(help_text="Date when fish was added to system")
    water_type = models.CharField(max_length=20, choices=WATER_TYPE_CHOICES, default='freshwater')
    
    # Physical Attributes
    quantity = models.IntegerField(default=1, help_text="Number of fish (for batch tracking)")
    average_weight = models.DecimalField(max_digits=6, decimal_places=2, help_text="Average weight in kg")
    total_weight = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, 
                                       help_text="Total weight of batch in kg")
    
    # Tank/Pond Information
    tank_pond_number = models.CharField(max_length=50, help_text="Tank or pond identifier")
    water_temperature = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True, 
                                           help_text="Water temperature in Celsius")
    ph_level = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True,
                                   help_text="pH level of water")
    
    # Status and Health
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    health_status = models.TextField(blank=True, null=True)
    
    # Origin
    source = models.CharField(max_length=100, help_text="Where the fish was acquired from")
    acquisition_date = models.DateField(default=timezone.now)
    acquisition_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Record keeping
    registered_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='registered_fish')
    registration_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-registration_date']
        verbose_name = 'Fish'
        verbose_name_plural = 'Fish'
    
    def __str__(self):
        if self.quantity > 1:
            return f"{self.tag_number} - {self.get_category_display()} Batch ({self.quantity} fish)"
        return f"{self.tag_number} - {self.get_category_display()} ({self.species})"
    
    def age_in_months(self):
        """Calculate age of fish in months"""
        from datetime import date
        today = date.today()
        months = (today.year - self.date_of_stocking.year) * 12 + (today.month - self.date_of_stocking.month)
        return months
    
    def save(self, *args, **kwargs):
        """Calculate total weight before saving"""
        if self.average_weight and self.quantity:
            self.total_weight = self.average_weight * self.quantity
        super().save(*args, **kwargs)


class Production(models.Model):
    """Model for tracking aquatic production (harvested fish, fingerlings, etc.)"""
    
    PRODUCTION_TYPE_CHOICES = [
        ('harvest', 'Harvest'),
        ('fingerlings', 'Fingerling Production'),
        ('eggs', 'Egg Collection'),
    ]
    
    fish = models.ForeignKey(Fish, on_delete=models.CASCADE, related_name='productions')
    production_type = models.CharField(max_length=20, choices=PRODUCTION_TYPE_CHOICES)
    quantity = models.IntegerField(help_text="Number of fish/fingerlings/eggs")
    weight = models.DecimalField(max_digits=8, decimal_places=2, help_text="Total weight in kg")
    production_date = models.DateField(default=timezone.now)
    quality_grade = models.CharField(max_length=50, blank=True, null=True, 
                                    help_text="Quality grade (A, B, C or Premium, Standard, etc.)")
    
    # Record keeping
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    recorded_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-production_date']
        verbose_name = 'Production Record'
        verbose_name_plural = 'Production Records'
    
    def __str__(self):
        return f"{self.fish.tag_number} - {self.get_production_type_display()} ({self.production_date})"


class Sale(models.Model):
    """Model for tracking fish sales"""
    
    fish = models.ForeignKey(Fish, on_delete=models.CASCADE, related_name='sales')
    quantity = models.IntegerField(help_text="Number of fish sold")
    weight = models.DecimalField(max_digits=8, decimal_places=2, help_text="Total weight in kg")
    price_per_kg = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price per kilogram")
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    
    buyer_name = models.CharField(max_length=100)
    buyer_contact = models.CharField(max_length=100, blank=True, null=True)
    sale_date = models.DateField(default=timezone.now)
    
    payment_status = models.CharField(max_length=20, choices=[
        ('paid', 'Paid'),
        ('pending', 'Pending'),
        ('partial', 'Partial'),
    ], default='paid')
    
    # Record keeping
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    recorded_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-sale_date']
        verbose_name = 'Sale Record'
        verbose_name_plural = 'Sale Records'
    
    def __str__(self):
        return f"Sale: {self.fish.tag_number} - {self.quantity} fish (${self.total_amount})"
    
    def save(self, *args, **kwargs):
        """Calculate total amount before saving"""
        if self.weight and self.price_per_kg:
            self.total_amount = self.weight * self.price_per_kg
        super().save(*args, **kwargs)
