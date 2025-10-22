from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q
from django.utils import timezone
from django.urls import reverse
from .models import Animal, Production, Sale
from datetime import datetime, timedelta
import json

# Create your views here.

class CustomLoginView(auth_views.LoginView):
    """Custom login view that redirects based on user type"""
    template_name = 'livestock/login.html'
    
    def get_success_url(self):
        """Redirect to appropriate dashboard based on user type"""
        user = self.request.user
        
        # Check if user has a profile and redirect accordingly
        if hasattr(user, 'profile'):
            if user.profile.is_admin():
                return reverse('livestock:dashboard')
            else:
                return reverse('livestock:vendor_dashboard')
        
        # Default to vendor dashboard if no profile (shouldn't happen)
        return reverse('livestock:vendor_dashboard')

def home(request):
    """Public home page view"""
    # Import models from all apps
    from poultry.models import Bird
    from aquatic.models import Fish
    from django.db.models import Sum
    
    # Get livestock statistics
    total_animals = Animal.objects.filter(status='active').count()
    total_cows = Animal.objects.filter(category='cow', status='active').count()
    total_sheep = Animal.objects.filter(category='sheep', status='active').count()
    total_goats = Animal.objects.filter(category='goat', status='active').count()
    
    # Get poultry statistics
    total_birds = Bird.objects.filter(status='active').count()
    total_chickens = Bird.objects.filter(category='chicken', status='active').count()
    total_ducks = Bird.objects.filter(category='duck', status='active').count()
    total_turkeys = Bird.objects.filter(category='turkey', status='active').count()
    
    # Get aquatic statistics
    total_fish_batches = Fish.objects.filter(status='active').count()
    total_fish_quantity = Fish.objects.filter(status='active').aggregate(
        total=Sum('quantity')
    )['total'] or 0
    total_tilapia = Fish.objects.filter(category='tilapia', status='active').count()
    total_catfish = Fish.objects.filter(category='catfish', status='active').count()
    
    context = {
        # Livestock
        'total_animals': total_animals,
        'total_cows': total_cows,
        'total_sheep': total_sheep,
        'total_goats': total_goats,
        # Poultry
        'total_birds': total_birds,
        'total_chickens': total_chickens,
        'total_ducks': total_ducks,
        'total_turkeys': total_turkeys,
        # Aquatic
        'total_fish_batches': total_fish_batches,
        'total_fish_quantity': total_fish_quantity,
        'total_tilapia': total_tilapia,
        'total_catfish': total_catfish,
    }
    
    return render(request, 'livestock/home.html', context)


@login_required
def dashboard(request):
    """Admin Dashboard view with statistics and chart data"""
    # Redirect vendors to their dashboard
    if hasattr(request.user, 'profile') and request.user.profile.is_vendor():
        return redirect('livestock:vendor_dashboard')
    
    # Get statistics
    total_animals = Animal.objects.filter(status='active').count()
    total_cows = Animal.objects.filter(category='cow', status='active').count()
    total_sheep = Animal.objects.filter(category='sheep', status='active').count()
    total_goats = Animal.objects.filter(category='goat', status='active').count()
    
    # Production stats by type
    production_by_type = Production.objects.values('production_type').annotate(
        count=Count('id'),
        total_quantity=Sum('quantity')
    ).order_by('-count')
    
    # Monthly sales data for the last 6 months
    today = timezone.now()
    six_months_ago = today - timedelta(days=180)
    monthly_sales = []
    monthly_revenue = []
    month_labels = []
    
    for i in range(5, -1, -1):
        month_start = today - timedelta(days=30*i)
        month_end = today - timedelta(days=30*(i-1)) if i > 0 else today
        
        sales_count = Sale.objects.filter(
            sale_date__gte=month_start,
            sale_date__lt=month_end,
            status='completed'
        ).count()
        
        revenue = Sale.objects.filter(
            sale_date__gte=month_start,
            sale_date__lt=month_end,
            status='completed'
        ).aggregate(total=Sum('sale_price'))['total'] or 0
        
        monthly_sales.append(sales_count)
        monthly_revenue.append(float(revenue))
        month_labels.append(month_start.strftime('%b %Y'))
    
    # Production stats
    total_production = Production.objects.count()
    
    # Sales stats
    total_sales = Sale.objects.filter(status='completed').count()
    total_revenue = Sale.objects.filter(status='completed').aggregate(
        total=Sum('sale_price')
    )['total'] or 0
    
    # Status distribution
    status_distribution = Animal.objects.values('status').annotate(
        count=Count('id')
    ).order_by('-count')
    
    # Recent animals
    recent_animals = Animal.objects.filter(status='active').order_by('-registration_date')[:5]
    
    # Recent production
    recent_production = Production.objects.order_by('-production_date')[:5]
    
    # Recent sales
    recent_sales = Sale.objects.order_by('-sale_date')[:5]
    
    # Prepare production chart data
    production_labels = []
    production_counts = []
    for item in production_by_type:
        prod_type_display = dict(Production.PRODUCTION_TYPE_CHOICES).get(item['production_type'], item['production_type'])
        production_labels.append(prod_type_display)
        production_counts.append(item['count'])
    
    # Prepare status chart data
    status_labels = []
    status_counts = []
    for item in status_distribution:
        status_display = dict(Animal.STATUS_CHOICES).get(item['status'], item['status'])
        status_labels.append(status_display)
        status_counts.append(item['count'])
    
    context = {
        'total_animals': total_animals,
        'total_cows': total_cows,
        'total_sheep': total_sheep,
        'total_goats': total_goats,
        'total_production': total_production,
        'total_sales': total_sales,
        'total_revenue': total_revenue,
        'recent_animals': recent_animals,
        'recent_production': recent_production,
        'recent_sales': recent_sales,
        # Chart data
        'production_labels_json': json.dumps(production_labels),
        'production_counts_json': json.dumps(production_counts),
        'monthly_sales_json': json.dumps(monthly_sales),
        'monthly_revenue_json': json.dumps(monthly_revenue),
        'month_labels_json': json.dumps(month_labels),
        'status_labels_json': json.dumps(status_labels),
        'status_counts_json': json.dumps(status_counts),
    }
    
    return render(request, 'livestock/dashboard.html', context)


@login_required
def vendor_dashboard(request):
    """Vendor-specific dashboard with limited view and sales focus"""
    # Get vendor's own records (if we want to filter by vendor in future)
    # For now, showing all data but with vendor-friendly presentation
    
    # Get statistics
    total_animals = Animal.objects.filter(status='active').count()
    total_cows = Animal.objects.filter(category='cow', status='active').count()
    total_sheep = Animal.objects.filter(category='sheep', status='active').count()
    total_goats = Animal.objects.filter(category='goat', status='active').count()
    
    # Sales stats - vendor's main focus
    total_sales = Sale.objects.filter(status='completed').count()
    pending_sales = Sale.objects.filter(status='pending').count()
    total_revenue = Sale.objects.filter(status='completed').aggregate(
        total=Sum('sale_price')
    )['total'] or 0
    
    # This month's revenue
    today = timezone.now()
    month_start = today.replace(day=1)
    monthly_revenue = Sale.objects.filter(
        sale_date__gte=month_start,
        status='completed'
    ).aggregate(total=Sum('sale_price'))['total'] or 0
    
    # Sales by category
    sales_by_category = Sale.objects.filter(status='completed').values(
        'animal__category'
    ).annotate(
        count=Count('id'),
        total_revenue=Sum('sale_price')
    ).order_by('-count')
    
    # Recent sales for vendor
    recent_sales = Sale.objects.order_by('-sale_date')[:10]
    
    # Available animals for sale
    available_animals = Animal.objects.filter(status='active').order_by('-registration_date')[:10]
    
    # Monthly sales trend (last 6 months)
    monthly_sales_data = []
    monthly_revenue_data = []
    month_labels = []
    
    for i in range(5, -1, -1):
        month_start = today - timedelta(days=30*i)
        month_end = today - timedelta(days=30*(i-1)) if i > 0 else today
        
        sales_count = Sale.objects.filter(
            sale_date__gte=month_start,
            sale_date__lt=month_end,
            status='completed'
        ).count()
        
        revenue = Sale.objects.filter(
            sale_date__gte=month_start,
            sale_date__lt=month_end,
            status='completed'
        ).aggregate(total=Sum('sale_price'))['total'] or 0
        
        monthly_sales_data.append(sales_count)
        monthly_revenue_data.append(float(revenue))
        month_labels.append(month_start.strftime('%b %Y'))
    
    # Prepare sales by category chart data
    category_labels = []
    category_revenue = []
    for item in sales_by_category:
        category_name = dict(Animal.ANIMAL_CATEGORY_CHOICES).get(
            item['animal__category'], 
            item['animal__category']
        )
        category_labels.append(category_name)
        category_revenue.append(float(item['total_revenue']))
    
    context = {
        'total_animals': total_animals,
        'total_cows': total_cows,
        'total_sheep': total_sheep,
        'total_goats': total_goats,
        'total_sales': total_sales,
        'pending_sales': pending_sales,
        'total_revenue': total_revenue,
        'monthly_revenue': monthly_revenue,
        'recent_sales': recent_sales,
        'available_animals': available_animals,
        # Chart data
        'monthly_sales_json': json.dumps(monthly_sales_data),
        'monthly_revenue_json': json.dumps(monthly_revenue_data),
        'month_labels_json': json.dumps(month_labels),
        'category_labels_json': json.dumps(category_labels),
        'category_revenue_json': json.dumps(category_revenue),
    }
    
    return render(request, 'livestock/vendor_dashboard.html', context)


@login_required
def animal_list(request):
    """List all animals with filtering"""
    animals = Animal.objects.all().order_by('-registration_date')
    
    # Filter by category
    category = request.GET.get('category')
    subcategory = None
    
    if category:
        # Check if it's a cow subcategory (dairy or beef)
        if category in ['dairy', 'beef']:
            subcategory = category
            animals = animals.filter(category='cow', purpose=category)
            category = 'cow'  # Set category to cow for display purposes
        # Check if it's a goat subcategory (goat_meat or fiber)
        elif category in ['goat_meat', 'fiber']:
            subcategory = 'meat' if category == 'goat_meat' else category
            animals = animals.filter(category='goat', purpose=subcategory)
            category = 'goat'  # Set category to goat for display purposes
        # Check if it's a sheep subcategory (wool, sheep_meat, or dual)
        elif category in ['wool', 'sheep_meat']:
            subcategory = 'meat' if category == 'sheep_meat' else category
            animals = animals.filter(category='sheep', purpose=subcategory)
            category = 'sheep'  # Set category to sheep for display purposes
        else:
            animals = animals.filter(category=category)
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        animals = animals.filter(status=status)
    
    # Search
    search = request.GET.get('search')
    if search:
        animals = animals.filter(
            Q(tag_number__icontains=search) |
            Q(name__icontains=search) |
            Q(breed__icontains=search)
        )
    
    context = {
        'animals': animals,
        'selected_category': category,
        'selected_subcategory': subcategory,
        'selected_status': status,
    }
    
    return render(request, 'livestock/animal_list.html', context)


@login_required
def animal_detail(request, pk):
    """View details of a single animal"""
    animal = get_object_or_404(Animal, pk=pk)
    
    # Get related production and sales
    productions = animal.productions.all().order_by('-production_date')
    sales = animal.sales.all().order_by('-sale_date')
    
    context = {
        'animal': animal,
        'productions': productions,
        'sales': sales,
    }
    
    return render(request, 'livestock/animal_detail.html', context)


@login_required
def animal_create(request):
    """Create a new animal"""
    # Get pre-selected category from URL parameter
    preselected_category = request.GET.get('category', '')
    
    if request.method == 'POST':
        try:
            # Get form data
            animal = Animal(
                tag_number=request.POST.get('tag_number'),
                name=request.POST.get('name', ''),
                category=request.POST.get('category'),
                purpose=request.POST.get('purpose', None),
                breed=request.POST.get('breed'),
                gender=request.POST.get('gender'),
                date_of_birth=request.POST.get('date_of_birth'),
                color=request.POST.get('color', ''),
                weight=request.POST.get('weight'),
                status=request.POST.get('status', 'active'),
                health_status=request.POST.get('health_status', ''),
                source=request.POST.get('source'),
                acquisition_date=request.POST.get('acquisition_date'),
                acquisition_cost=request.POST.get('acquisition_cost', 0),
                notes=request.POST.get('notes', ''),
                registered_by=request.user
            )
            animal.save()
            messages.success(request, f'Animal {animal.tag_number} registered successfully!')
            return redirect('livestock:animal_detail', pk=animal.pk)
        except Exception as e:
            messages.error(request, f'Error registering animal: {str(e)}')
    
    # Filter category choices based on preselected category
    if preselected_category:
        # Show only the preselected category
        category_choices = [choice for choice in Animal.ANIMAL_CATEGORY_CHOICES 
                          if choice[0] == preselected_category]
    else:
        # Show all categories
        category_choices = Animal.ANIMAL_CATEGORY_CHOICES
    
    context = {
        'category_choices': category_choices,
        'purpose_choices': Animal.COW_PURPOSE_CHOICES,
        'gender_choices': Animal.GENDER_CHOICES,
        'status_choices': Animal.STATUS_CHOICES,
        'preselected_category': preselected_category,
    }
    return render(request, 'livestock/animal_form.html', context)


@login_required
def animal_edit(request, pk):
    """Edit an existing animal"""
    animal = get_object_or_404(Animal, pk=pk)
    
    if request.method == 'POST':
        try:
            # Update animal data
            animal.tag_number = request.POST.get('tag_number')
            animal.name = request.POST.get('name', '')
            animal.category = request.POST.get('category')
            animal.purpose = request.POST.get('purpose', None)
            animal.breed = request.POST.get('breed')
            animal.gender = request.POST.get('gender')
            animal.date_of_birth = request.POST.get('date_of_birth')
            animal.color = request.POST.get('color', '')
            animal.weight = request.POST.get('weight')
            animal.status = request.POST.get('status')
            animal.health_status = request.POST.get('health_status', '')
            animal.source = request.POST.get('source')
            animal.acquisition_date = request.POST.get('acquisition_date')
            animal.acquisition_cost = request.POST.get('acquisition_cost', 0)
            animal.notes = request.POST.get('notes', '')
            animal.save()
            
            messages.success(request, f'Animal {animal.tag_number} updated successfully!')
            return redirect('livestock:animal_detail', pk=animal.pk)
        except Exception as e:
            messages.error(request, f'Error updating animal: {str(e)}')
    
    # When editing, show only the animal's current category
    category_choices = [choice for choice in Animal.ANIMAL_CATEGORY_CHOICES 
                      if choice[0] == animal.category]
    
    context = {
        'animal': animal,
        'category_choices': category_choices,
        'purpose_choices': Animal.COW_PURPOSE_CHOICES,
        'gender_choices': Animal.GENDER_CHOICES,
        'status_choices': Animal.STATUS_CHOICES,
        'is_edit': True,
    }
    return render(request, 'livestock/animal_form.html', context)


@login_required
def animal_delete(request, pk):
    """Delete an animal"""
    animal = get_object_or_404(Animal, pk=pk)
    
    if request.method == 'POST':
        tag_number = animal.tag_number
        animal.delete()
        messages.success(request, f'Animal {tag_number} deleted successfully!')
        return redirect('livestock:animal_list')
    
    context = {
        'animal': animal,
    }
    return render(request, 'livestock/animal_confirm_delete.html', context)


@login_required
def production_list(request):
    """List all production records"""
    productions = Production.objects.select_related('animal').order_by('-production_date')
    
    # Filter by production type
    production_type = request.GET.get('type')
    if production_type:
        productions = productions.filter(production_type=production_type)
    
    # Filter by animal category
    category = request.GET.get('category')
    if category:
        productions = productions.filter(animal__category=category)
    
    context = {
        'productions': productions,
        'selected_type': production_type,
        'selected_category': category,
    }
    
    return render(request, 'livestock/production_list.html', context)


@login_required
def production_detail(request, pk):
    """View details of a single production record"""
    production = get_object_or_404(Production, pk=pk)
    
    context = {
        'production': production,
    }
    
    return render(request, 'livestock/production_detail.html', context)


@login_required
def sale_list(request):
    """List all sales"""
    sales = Sale.objects.select_related('animal').order_by('-sale_date')
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        sales = sales.filter(status=status)
    
    # Filter by payment status
    payment_status = request.GET.get('payment_status')
    if payment_status:
        sales = sales.filter(payment_status=payment_status)
    
    context = {
        'sales': sales,
        'selected_status': status,
        'selected_payment_status': payment_status,
    }
    
    return render(request, 'livestock/sale_list.html', context)


@login_required
def sale_detail(request, pk):
    """View details of a single sale"""
    sale = get_object_or_404(Sale, pk=pk)
    
    context = {
        'sale': sale,
    }
    
    return render(request, 'livestock/sale_detail.html', context)
