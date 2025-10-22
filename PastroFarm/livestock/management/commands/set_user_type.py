from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from livestock.models import UserProfile


class Command(BaseCommand):
    help = 'Set user type (admin or vendor) for a specific user'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username to update')
        parser.add_argument('user_type', type=str, choices=['admin', 'vendor'], help='User type: admin or vendor')

    def handle(self, *args, **options):
        username = options['username']
        user_type = options['user_type']
        
        try:
            user = User.objects.get(username=username)
            profile, created = UserProfile.objects.get_or_create(user=user)
            profile.user_type = user_type
            profile.save()
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully set user "{username}" as {user_type}'
                )
            )
        except User.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(
                    f'User "{username}" does not exist'
                )
            )
