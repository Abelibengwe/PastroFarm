from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q
from django.utils import timezone
from .models import Bird, Production, Sale
from datetime import datetime

# Create your views here.

@login_required
def bird_list(request):
    """List all birds with filtering and subcategories"""
    birds = Bird.objects.all().order_by('-registration_date')
    
    # Filter by category
    category = request.GET.get('category')
    subcategory = None
    
    if category:
        # Check if it's a chicken subcategory (layers or broilers)
        if category in ['layers', 'broilers']:
            subcategory = category
            birds = birds.filter(category='chicken', purpose=category)
            category = 'chicken'
        # Check if it's a duck subcategory (duck_layers or duck_meat)
        elif category in ['duck_layers', 'duck_meat']:
            subcategory = 'layers' if category == 'duck_layers' else 'meat'
            birds = birds.filter(category='duck', purpose=subcategory)
            category = 'duck'
        # Check if it's a turkey subcategory (turkey_meat or breeding)
        elif category in ['turkey_meat', 'breeding']:
            subcategory = 'meat' if category == 'turkey_meat' else 'breeding'
            birds = birds.filter(category='turkey', purpose=subcategory)
            category = 'turkey'
        # Check if it's a goose subcategory (goose_meat, eggs, or down)
        elif category in ['goose_meat', 'eggs', 'down']:
            subcategory = 'meat' if category == 'goose_meat' else category
            birds = birds.filter(category='goose', purpose=subcategory)
            category = 'goose'
        else:
            birds = birds.filter(category=category)
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        birds = birds.filter(status=status)
    
    # Search
    search = request.GET.get('search')
    if search:
        birds = birds.filter(
            Q(tag_number__icontains=search) |
            Q(name__icontains=search) |
            Q(breed__icontains=search)
        )
    
    context = {
        'birds': birds,
        'selected_category': category,
        'selected_subcategory': subcategory,
        'selected_status': status,
    }
    
    return render(request, 'poultry/bird_list.html', context)


@login_required
def bird_create(request):
    """Create a new bird"""
    # TODO: Implement bird creation form
    messages.info(request, 'Bird creation form - Coming soon')
    return redirect('poultry:bird_list')


@login_required
def bird_detail(request, pk):
    """View bird details"""
    bird = get_object_or_404(Bird, pk=pk)
    context = {
        'bird': bird,
    }
    return render(request, 'poultry/bird_detail.html', context)


@login_required
def bird_edit(request, pk):
    """Edit bird information"""
    bird = get_object_or_404(Bird, pk=pk)
    # TODO: Implement bird edit form
    messages.info(request, 'Bird edit form - Coming soon')
    return redirect('poultry:bird_detail', pk=pk)


@login_required
def bird_delete(request, pk):
    """Delete a bird"""
    bird = get_object_or_404(Bird, pk=pk)
    if request.method == 'POST':
        bird.delete()
        messages.success(request, f'Bird {bird.tag_number} has been deleted.')
        return redirect('poultry:bird_list')
    
    context = {
        'bird': bird,
    }
    return render(request, 'poultry/bird_confirm_delete.html', context)


@login_required
def production_list(request):
    """List all production records"""
    productions = Production.objects.all()
    context = {
        'productions': productions,
    }
    return render(request, 'poultry/production_list.html', context)


@login_required
def production_detail(request, pk):
    """View production record details"""
    production = get_object_or_404(Production, pk=pk)
    context = {
        'production': production,
    }
    return render(request, 'poultry/production_detail.html', context)


@login_required
def sale_list(request):
    """List all sales"""
    sales = Sale.objects.all()
    context = {
        'sales': sales,
    }
    return render(request, 'poultry/sale_list.html', context)


@login_required
def sale_detail(request, pk):
    """View sale details"""
    sale = get_object_or_404(Sale, pk=pk)
    context = {
        'sale': sale,
    }
    return render(request, 'poultry/sale_detail.html', context)
