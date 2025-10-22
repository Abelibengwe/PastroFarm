"""
Django management command to populate the database with sample livestock data.
Usage: python manage.py populate_data
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from livestock.models import Animal, Production, Sale
from django.utils import timezone
from datetime import timedelta
import random
from decimal import Decimal

class Command(BaseCommand):
    help = 'Populates the database with sample livestock data (animals, production, sales)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--animals',
            type=int,
            default=1000,
            help='Number of animals to create (default: 1000)'
        )
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before populating'
        )

    def handle(self, *args, **options):
        num_animals = options['animals']
        clear_data = options['clear']

        # Clear existing data if requested
        if clear_data:
            self.stdout.write(self.style.WARNING('Clearing existing data...'))
            Animal.objects.all().delete()
            Production.objects.all().delete()
            Sale.objects.all().delete()
            self.stdout.write(self.style.SUCCESS('Data cleared!'))

        # Get or create a user for record keeping
        user, created = User.objects.get_or_create(
            username='system',
            defaults={
                'email': 'system@pastrofarm.com',
                'first_name': 'System',
                'last_name': 'Admin'
            }
        )
        if created:
            user.set_password('system123')
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Created system user'))

        self.stdout.write(self.style.SUCCESS(f'Starting to populate database with {num_animals} animals...'))

        # Animal data
        cow_breeds = ['Holstein', 'Jersey', 'Angus', 'Hereford', 'Simmental', 'Charolais', 'Limousin']
        sheep_breeds = ['Merino', 'Suffolk', 'Dorper', 'Hampshire', 'Texel', 'Romney', 'Border Leicester']
        goat_breeds = ['Boer', 'Saanen', 'Nubian', 'Alpine', 'Toggenburg', 'LaMancha', 'Oberhasli']
        
        colors = ['White', 'Black', 'Brown', 'Tan', 'Mixed', 'Spotted', 'Gray', 'Red', 'Black & White']
        sources = ['Local Farm', 'Auction', 'Breeding', 'Import', 'Trade', 'Purchase', 'Gift']
        statuses = ['active', 'active', 'active', 'active', 'sold', 'deceased']  # More active animals

        animals_created = 0
        production_created = 0
        sales_created = 0

        # Create animals
        self.stdout.write('Creating animals...')
        for i in range(num_animals):
            # Randomly select category
            category = random.choice(['cow', 'sheep', 'goat'])
            
            # Select breed based on category
            if category == 'cow':
                breed = random.choice(cow_breeds)
                weight_range = (300, 800)
                price_range = (500, 2500)
            elif category == 'sheep':
                breed = random.choice(sheep_breeds)
                weight_range = (40, 120)
                price_range = (100, 500)
            else:  # goat
                breed = random.choice(goat_breeds)
                weight_range = (30, 100)
                price_range = (80, 400)

            # Generate random date of birth (1 month to 10 years ago)
            days_old = random.randint(30, 3650)
            date_of_birth = timezone.now().date() - timedelta(days=days_old)
            
            # Generate acquisition date (should be after birth)
            acquisition_days = random.randint(0, min(365, days_old - 30))
            acquisition_date = timezone.now().date() - timedelta(days=acquisition_days)

            # Generate tag number
            tag_number = f"{category[0].upper()}{i+1:04d}"

            # Create animal
            animal = Animal.objects.create(
                tag_number=tag_number,
                name=f"{breed} {random.choice(['Star', 'Lucky', 'Buddy', 'Princess', 'Max', 'Bella', 'Duke', 'Lady', 'Chief', 'Daisy'])}" if random.random() > 0.3 else None,
                category=category,
                breed=breed,
                gender=random.choice(['male', 'female']),
                date_of_birth=date_of_birth,
                color=random.choice(colors),
                weight=Decimal(random.uniform(*weight_range)).quantize(Decimal('0.01')),
                status=random.choice(statuses),
                health_status=random.choice([
                    'Excellent health',
                    'Good condition',
                    'Healthy',
                    'Under observation',
                    'Recently vaccinated',
                    None
                ]),
                source=random.choice(sources),
                acquisition_date=acquisition_date,
                acquisition_cost=Decimal(random.uniform(*price_range)).quantize(Decimal('0.01')),
                registered_by=user,
                notes=f"Imported data - {category} from {random.choice(sources)}" if random.random() > 0.7 else None
            )
            animals_created += 1

            # Create production records for some animals (60% chance)
            if random.random() < 0.6:
                num_productions = random.randint(1, 5)
                
                for _ in range(num_productions):
                    # Determine production type based on category
                    if category == 'cow':
                        prod_type = random.choice(['milk', 'milk', 'milk', 'offspring'])
                        if prod_type == 'milk':
                            quantity = Decimal(random.uniform(10, 40)).quantize(Decimal('0.01'))
                            unit = 'liters'
                        else:
                            quantity = Decimal(1)
                            unit = 'calf'
                    elif category == 'sheep':
                        prod_type = random.choice(['wool', 'wool', 'offspring'])
                        if prod_type == 'wool':
                            quantity = Decimal(random.uniform(2, 8)).quantize(Decimal('0.01'))
                            unit = 'kg'
                        else:
                            quantity = Decimal(1)
                            unit = 'lamb'
                    else:  # goat
                        prod_type = random.choice(['milk', 'offspring'])
                        if prod_type == 'milk':
                            quantity = Decimal(random.uniform(2, 6)).quantize(Decimal('0.01'))
                            unit = 'liters'
                        else:
                            quantity = Decimal(1)
                            unit = 'kid'

                    # Random production date (within last 180 days, after acquisition)
                    days_back = random.randint(1, min(180, acquisition_days))
                    production_date = timezone.now().date() - timedelta(days=days_back)

                    Production.objects.create(
                        animal=animal,
                        production_type=prod_type,
                        quantity=quantity,
                        unit=unit,
                        production_date=production_date,
                        quality_grade=random.choice(['A', 'B', 'Premium', 'Standard', None]),
                        recorded_by=user,
                        notes=f"Regular {prod_type} production" if random.random() > 0.8 else None
                    )
                    production_created += 1

            # Create sale record for sold animals
            if animal.status == 'sold':
                # Sale date should be recent (within last 90 days)
                sale_days_back = random.randint(1, 90)
                sale_date = timezone.now().date() - timedelta(days=sale_days_back)
                
                # Calculate sale price (usually higher than acquisition cost)
                profit_margin = random.uniform(1.1, 1.8)  # 10% to 80% profit
                sale_price = animal.acquisition_cost * Decimal(profit_margin)

                Sale.objects.create(
                    animal=animal,
                    buyer_name=random.choice([
                        'John Smith', 'Maria Garcia', 'Ahmed Hassan', 'Li Wang',
                        'Emma Johnson', 'Carlos Rodriguez', 'Fatima Ali', 'David Brown',
                        'Sarah Wilson', 'Mohammed Ahmed', 'Anna Chen', 'James Taylor'
                    ]),
                    buyer_contact=f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
                    buyer_address=f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Maple', 'Pine'])} St, {random.choice(['Springfield', 'Riverside', 'Fairview', 'Georgetown'])}",
                    sale_date=sale_date,
                    sale_price=sale_price.quantize(Decimal('0.01')),
                    payment_method=random.choice(['Cash', 'Bank Transfer', 'Check', 'Mobile Money']),
                    payment_status=random.choice(['paid', 'paid', 'paid', 'partial']),
                    status='completed',
                    recorded_by=user,
                    notes=f"Sale completed successfully" if random.random() > 0.7 else None
                )
                sales_created += 1

            # Progress indicator
            if (i + 1) % 100 == 0:
                self.stdout.write(f'  Created {i + 1}/{num_animals} animals...')

        self.stdout.write(self.style.SUCCESS(f'\n✅ Database population completed!'))
        self.stdout.write(self.style.SUCCESS(f'  - Animals created: {animals_created}'))
        self.stdout.write(self.style.SUCCESS(f'  - Production records: {production_created}'))
        self.stdout.write(self.style.SUCCESS(f'  - Sales records: {sales_created}'))
        self.stdout.write(self.style.SUCCESS(f'\nYou can now view your data at http://127.0.0.1:8000/'))
