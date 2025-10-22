from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from poultry.models import Bird
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Populate the database with 234 sample bird records'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample bird data...')
        
        # Get or create a default user
        user, created = User.objects.get_or_create(
            username='admin',
            defaults={'is_staff': True, 'is_superuser': True}
        )
        if created:
            user.set_password('admin')
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Created admin user'))
        
        # Clear existing birds
        Bird.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared existing bird data'))
        
        # Chicken breeds and data
        chicken_breeds = [
            'Rhode Island Red', 'Leghorn', 'Plymouth Rock', 'Sussex', 'Orpington',
            'Wyandotte', 'Australorp', 'Brahma', 'Silkie', 'Cochin'
        ]
        
        duck_breeds = [
            'Pekin', 'Muscovy', 'Khaki Campbell', 'Runner', 'Rouen',
            'Cayuga', 'Swedish', 'Mallard', 'Call Duck', 'Crested'
        ]
        
        turkey_breeds = [
            'Broad Breasted White', 'Bourbon Red', 'Narragansett', 'Bronze',
            'Royal Palm', 'Black Spanish', 'White Holland'
        ]
        
        goose_breeds = [
            'Toulouse', 'Embden', 'Chinese', 'African', 'Pilgrim',
            'Sebastopol', 'American Buff', 'Roman'
        ]
        
        colors = ['White', 'Black', 'Brown', 'Gray', 'Mixed', 'Golden', 'Red', 'Blue']
        sources = ['Farm Bred', 'Local Hatchery', 'Imported', 'Auction', 'Private Seller']
        statuses = ['active', 'active', 'active', 'active', 'sold', 'deceased']  # More active birds
        
        birds_created = 0
        
        # Create 100 chickens (layers and broilers)
        for i in range(100):
            purpose = random.choice(['layers', 'broilers', 'dual'])
            Bird.objects.create(
                tag_number=f'CH-{1000 + i}',
                name=f'Chicken {i+1}' if random.random() > 0.5 else None,
                category='chicken',
                purpose=purpose,
                breed=random.choice(chicken_breeds),
                gender=random.choice(['male', 'female']),
                date_of_birth=datetime.now().date() - timedelta(days=random.randint(30, 730)),
                color=random.choice(colors),
                weight=round(random.uniform(1.5, 4.5), 2),
                status=random.choice(statuses),
                health_status='Good' if random.random() > 0.2 else 'Needs attention',
                source=random.choice(sources),
                acquisition_date=datetime.now().date() - timedelta(days=random.randint(40, 800)),
                acquisition_cost=round(random.uniform(5.0, 25.0), 2),
                registered_by=user,
                notes=f'Purpose: {purpose.capitalize()}. Batch #{random.randint(1, 20)}' if random.random() > 0.7 else None
            )
            birds_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'Created {birds_created} chickens'))
        
        # Create 70 ducks (layers and meat)
        for i in range(70):
            purpose = random.choice(['layers', 'meat', 'dual'])
            Bird.objects.create(
                tag_number=f'DK-{2000 + i}',
                name=f'Duck {i+1}' if random.random() > 0.6 else None,
                category='duck',
                purpose=purpose,
                breed=random.choice(duck_breeds),
                gender=random.choice(['male', 'female']),
                date_of_birth=datetime.now().date() - timedelta(days=random.randint(30, 700)),
                color=random.choice(colors),
                weight=round(random.uniform(2.0, 5.5), 2),
                status=random.choice(statuses),
                health_status='Good' if random.random() > 0.2 else 'Under observation',
                source=random.choice(sources),
                acquisition_date=datetime.now().date() - timedelta(days=random.randint(40, 750)),
                acquisition_cost=round(random.uniform(10.0, 35.0), 2),
                registered_by=user,
                notes=f'Purpose: {purpose.capitalize()}. Pond group #{random.randint(1, 10)}' if random.random() > 0.7 else None
            )
            birds_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'Created 70 ducks (Total: {birds_created})'))
        
        # Create 40 turkeys (meat and breeding)
        for i in range(40):
            purpose = random.choice(['meat', 'breeding'])
            Bird.objects.create(
                tag_number=f'TK-{3000 + i}',
                name=f'Turkey {i+1}' if random.random() > 0.5 else None,
                category='turkey',
                purpose=purpose,
                breed=random.choice(turkey_breeds),
                gender=random.choice(['male', 'female']),
                date_of_birth=datetime.now().date() - timedelta(days=random.randint(60, 900)),
                color=random.choice(colors),
                weight=round(random.uniform(5.0, 15.0), 2),
                status=random.choice(statuses),
                health_status='Excellent' if random.random() > 0.3 else 'Good',
                source=random.choice(sources),
                acquisition_date=datetime.now().date() - timedelta(days=random.randint(70, 950)),
                acquisition_cost=round(random.uniform(30.0, 80.0), 2),
                registered_by=user,
                notes=f'Purpose: {purpose.capitalize()}. Pen #{random.randint(1, 8)}' if random.random() > 0.7 else None
            )
            birds_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'Created 40 turkeys (Total: {birds_created})'))
        
        # Create 24 geese (meat, eggs, and down)
        for i in range(24):
            purpose = random.choice(['meat', 'eggs', 'down'])
            Bird.objects.create(
                tag_number=f'GS-{4000 + i}',
                name=f'Goose {i+1}' if random.random() > 0.4 else None,
                category='goose',
                purpose=purpose,
                breed=random.choice(goose_breeds),
                gender=random.choice(['male', 'female']),
                date_of_birth=datetime.now().date() - timedelta(days=random.randint(90, 1200)),
                color=random.choice(colors),
                weight=round(random.uniform(4.0, 10.0), 2),
                status=random.choice(statuses),
                health_status='Good' if random.random() > 0.2 else 'Excellent',
                source=random.choice(sources),
                acquisition_date=datetime.now().date() - timedelta(days=random.randint(100, 1250)),
                acquisition_cost=round(random.uniform(25.0, 70.0), 2),
                registered_by=user,
                notes=f'Purpose: {purpose.capitalize()}. Flock #{random.randint(1, 5)}' if random.random() > 0.7 else None
            )
            birds_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'Created 24 geese (Total: {birds_created})'))
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created {birds_created} bird records!'))
        
        # Print summary
        self.stdout.write('\n' + '='*50)
        self.stdout.write('SUMMARY:')
        self.stdout.write('='*50)
        self.stdout.write(f'Total Birds: {Bird.objects.count()}')
        self.stdout.write(f'Chickens: {Bird.objects.filter(category="chicken").count()}')
        self.stdout.write(f'  - Layers: {Bird.objects.filter(category="chicken", purpose="layers").count()}')
        self.stdout.write(f'  - Broilers: {Bird.objects.filter(category="chicken", purpose="broilers").count()}')
        self.stdout.write(f'  - Dual Purpose: {Bird.objects.filter(category="chicken", purpose="dual").count()}')
        self.stdout.write(f'Ducks: {Bird.objects.filter(category="duck").count()}')
        self.stdout.write(f'  - Layers: {Bird.objects.filter(category="duck", purpose="layers").count()}')
        self.stdout.write(f'  - Meat: {Bird.objects.filter(category="duck", purpose="meat").count()}')
        self.stdout.write(f'  - Dual Purpose: {Bird.objects.filter(category="duck", purpose="dual").count()}')
        self.stdout.write(f'Turkeys: {Bird.objects.filter(category="turkey").count()}')
        self.stdout.write(f'  - Meat: {Bird.objects.filter(category="turkey", purpose="meat").count()}')
        self.stdout.write(f'  - Breeding: {Bird.objects.filter(category="turkey", purpose="breeding").count()}')
        self.stdout.write(f'Geese: {Bird.objects.filter(category="goose").count()}')
        self.stdout.write(f'  - Meat: {Bird.objects.filter(category="goose", purpose="meat").count()}')
        self.stdout.write(f'  - Eggs: {Bird.objects.filter(category="goose", purpose="eggs").count()}')
        self.stdout.write(f'  - Down: {Bird.objects.filter(category="goose", purpose="down").count()}')
        self.stdout.write('='*50)
