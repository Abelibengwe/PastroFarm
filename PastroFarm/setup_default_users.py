"""
Quick setup script to create default admin and vendor users.
Run this with: python setup_default_users.py
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PastroFarm.settings')
django.setup()

from django.contrib.auth.models import User
from livestock.models import UserProfile


def create_default_users():
    print("=" * 60)
    print("PastroFarm - Creating Default Users")
    print("=" * 60)
    
    # Create admin user
    print("\n[1/2] Creating Admin User...")
    try:
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@pastrofarm.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            print("  ✓ Admin user 'admin' created successfully!")
        else:
            print("  ✓ Admin user 'admin' already exists!")
        
        # Set user type to admin
        admin_profile, profile_created = UserProfile.objects.get_or_create(user=admin_user)
        admin_profile.user_type = 'admin'
        admin_profile.phone_number = '+1234567890'
        admin_profile.address = 'Admin Office, PastroFarm HQ'
        admin_profile.save()
        print("  ✓ User type: Administrator")
        print("  ✓ Username: admin")
        print("  ✓ Password: admin123")
        
    except Exception as e:
        print(f"  ✗ Error creating admin user: {e}")
    
    # Create vendor user
    print("\n[2/2] Creating Vendor User...")
    try:
        vendor_user, created = User.objects.get_or_create(
            username='vendor',
            defaults={
                'email': 'vendor@pastrofarm.com',
                'first_name': 'Vendor',
                'last_name': 'User',
                'is_staff': False,
                'is_superuser': False
            }
        )
        if created:
            vendor_user.set_password('vendor123')
            vendor_user.save()
            print("  ✓ Vendor user 'vendor' created successfully!")
        else:
            print("  ✓ Vendor user 'vendor' already exists!")
        
        # Set user type to vendor
        vendor_profile, profile_created = UserProfile.objects.get_or_create(user=vendor_user)
        vendor_profile.user_type = 'vendor'
        vendor_profile.phone_number = '+9876543210'
        vendor_profile.address = 'Sales Office, PastroFarm'
        vendor_profile.save()
        print("  ✓ User type: Vendor")
        print("  ✓ Username: vendor")
        print("  ✓ Password: vendor123")
        
    except Exception as e:
        print(f"  ✗ Error creating vendor user: {e}")
    
    print("\n" + "=" * 60)
    print("Setup Complete!")
    print("=" * 60)
    print("\n📋 LOGIN CREDENTIALS:")
    print("-" * 60)
    print("  ADMIN:")
    print("    Username: admin")
    print("    Password: admin123")
    print("    Dashboard: Admin Dashboard (📊)")
    print("    Access: Full system access + Django admin")
    print()
    print("  VENDOR:")
    print("    Username: vendor")
    print("    Password: vendor123")
    print("    Dashboard: Vendor Dashboard (🏪)")
    print("    Access: Sales-focused interface")
    print("-" * 60)
    print("\n🌐 Next Steps:")
    print("  1. Start the development server: python manage.py runserver")
    print("  2. Visit: http://127.0.0.1:8000/")
    print("  3. Login with either admin or vendor credentials")
    print("  4. You'll be redirected to the appropriate dashboard")
    print()
    print("💡 Tip: You can change user types in Django admin (/admin/)")
    print("=" * 60)


if __name__ == "__main__":
    create_default_users()
