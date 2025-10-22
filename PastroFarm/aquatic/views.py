from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q
from django.utils import timezone
from .models import Fish, Production, Sale
from datetime import datetime

# Create your views here.

@login_required
def fish_list(request):
    """List all fish with filtering and subcategories"""
    fish_list = Fish.objects.all().order_by('-registration_date')
    
    # Filter by category
    category = request.GET.get('category')
    subcategory = None
    
    if category:
        # Check if it's a tilapia subcategory
        if category in ['tilapia_food', 'tilapia_breeding', 'tilapia_fingerlings']:
            purpose_map = {'tilapia_food': 'food', 'tilapia_breeding': 'breeding', 'tilapia_fingerlings': 'fingerlings'}
            subcategory = purpose_map[category]
            fish_list = fish_list.filter(category='tilapia', purpose=subcategory)
            category = 'tilapia'
        # Check if it's a catfish subcategory
        elif category in ['catfish_food', 'catfish_breeding', 'catfish_fingerlings']:
            purpose_map = {'catfish_food': 'food', 'catfish_breeding': 'breeding', 'catfish_fingerlings': 'fingerlings'}
            subcategory = purpose_map[category]
            fish_list = fish_list.filter(category='catfish', purpose=subcategory)
            category = 'catfish'
        # Check if it's a carp subcategory
        elif category in ['carp_food', 'carp_breeding', 'carp_ornamental']:
            purpose_map = {'carp_food': 'food', 'carp_breeding': 'breeding', 'carp_ornamental': 'ornamental'}
            subcategory = purpose_map[category]
            fish_list = fish_list.filter(category='carp', purpose=subcategory)
            category = 'carp'
        # Check if it's a trout subcategory
        elif category in ['trout_food', 'trout_breeding', 'trout_sport']:
            purpose_map = {'trout_food': 'food', 'trout_breeding': 'breeding', 'trout_sport': 'sport'}
            subcategory = purpose_map[category]
            fish_list = fish_list.filter(category='trout', purpose=subcategory)
            category = 'trout'
        else:
            fish_list = fish_list.filter(category=category)
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        fish_list = fish_list.filter(status=status)
    
    # Filter by water type
    water_type = request.GET.get('water_type')
    if water_type:
        fish_list = fish_list.filter(water_type=water_type)
    
    # Search
    search = request.GET.get('search')
    if search:
        fish_list = fish_list.filter(
            Q(tag_number__icontains=search) |
            Q(name__icontains=search) |
            Q(species__icontains=search) |
            Q(tank_pond_number__icontains=search)
        )
    
    context = {
        'fish_list': fish_list,
        'selected_category': category,
        'selected_subcategory': subcategory,
        'selected_status': status,
        'selected_water_type': water_type,
    }
    
    return render(request, 'aquatic/fish_list.html', context)


@login_required
def fish_detail(request, pk):
    """View fish details"""
    fish = get_object_or_404(Fish, pk=pk)
    
    # Get production and sales records
    productions = fish.productions.all()
    sales = fish.sales.all()
    
    context = {
        'fish': fish,
        'productions': productions,
        'sales': sales,
    }
    
    return render(request, 'aquatic/fish_detail.html', context)


@login_required
def dashboard(request):
    """Aquatic dashboard with statistics"""
    
    # Get total counts
    total_fish = Fish.objects.filter(status='active').count()
    total_tilapia = Fish.objects.filter(category='tilapia', status='active').count()
    total_catfish = Fish.objects.filter(category='catfish', status='active').count()
    total_carp = Fish.objects.filter(category='carp', status='active').count()
    
    # Get total fish quantity (sum of all batches)
    total_fish_quantity = Fish.objects.filter(status='active').aggregate(
        total=Sum('quantity')
    )['total'] or 0
    
    # Get total weight
    total_weight = Fish.objects.filter(status='active').aggregate(
        total=Sum('total_weight')
    )['total'] or 0
    
    # Recent productions
    recent_productions = Production.objects.all()[:10]
    
    # Recent sales
    recent_sales = Sale.objects.all()[:10]
    
    # Sales statistics
    total_sales = Sale.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0
    
    context = {
        'total_fish': total_fish,
        'total_tilapia': total_tilapia,
        'total_catfish': total_catfish,
        'total_carp': total_carp,
        'total_fish_quantity': total_fish_quantity,
        'total_weight': total_weight,
        'recent_productions': recent_productions,
        'recent_sales': recent_sales,
        'total_sales': total_sales,
    }
    
    return render(request, 'aquatic/dashboard.html', context)
