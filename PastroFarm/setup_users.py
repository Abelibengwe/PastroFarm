"""
Quick setup script to create admin and vendor users for testing.
Run this with: python setup_users.py
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PastroFarm.settings')
django.setup()

from django.contrib.auth.models import User
from livestock.models import UserProfile


def create_users():
    print("=" * 50)
    print("PastroFarm User Setup")
    print("=" * 50)
    
    # Create admin user
    admin_username = input("\nEnter admin username (default: admin): ").strip() or "admin"
    admin_email = input("Enter admin email (default: admin@pastrofarm.com): ").strip() or "admin@pastrofarm.com"
    admin_password = input("Enter admin password (default: admin123): ").strip() or "admin123"
    
    try:
        admin_user, created = User.objects.get_or_create(
            username=admin_username,
            defaults={
                'email': admin_email,
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password(admin_password)
            admin_user.save()
            print(f"✓ Admin user '{admin_username}' created successfully!")
        else:
            print(f"✓ Admin user '{admin_username}' already exists!")
        
        # Set user type to admin
        admin_profile, _ = UserProfile.objects.get_or_create(user=admin_user)
        admin_profile.user_type = 'admin'
        admin_profile.save()
        print(f"✓ User type set to: Administrator")
        
    except Exception as e:
        print(f"✗ Error creating admin user: {e}")
    
    print("\n" + "-" * 50)
    
    # Create vendor user
    vendor_username = input("\nEnter vendor username (default: vendor): ").strip() or "vendor"
    vendor_email = input("Enter vendor email (default: vendor@pastrofarm.com): ").strip() or "vendor@pastrofarm.com"
    vendor_password = input("Enter vendor password (default: vendor123): ").strip() or "vendor123"
    
    try:
        vendor_user, created = User.objects.get_or_create(
            username=vendor_username,
            defaults={
                'email': vendor_email,
                'is_staff': False,
                'is_superuser': False
            }
        )
        if created:
            vendor_user.set_password(vendor_password)
            vendor_user.save()
            print(f"✓ Vendor user '{vendor_username}' created successfully!")
        else:
            print(f"✓ Vendor user '{vendor_username}' already exists!")
        
        # Set user type to vendor
        vendor_profile, _ = UserProfile.objects.get_or_create(user=vendor_user)
        vendor_profile.user_type = 'vendor'
        vendor_profile.save()
        print(f"✓ User type set to: Vendor")
        
    except Exception as e:
        print(f"✗ Error creating vendor user: {e}")
    
    print("\n" + "=" * 50)
    print("Setup complete!")
    print("=" * 50)
    print("\nYou can now login with:")
    print(f"  Admin:  {admin_username} / {admin_password}")
    print(f"  Vendor: {vendor_username} / {vendor_password}")
    print("\nAdmin will see the Admin Dashboard (📊)")
    print("Vendor will see the Vendor Dashboard (🏪)")
    print("=" * 50)


if __name__ == "__main__":
    create_users()
