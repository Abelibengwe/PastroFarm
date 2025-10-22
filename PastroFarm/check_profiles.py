import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PastroFarm.settings')
django.setup()

from django.contrib.auth.models import User
from livestock.models import UserProfile

print("=" * 60)
print("Checking User Profiles")
print("=" * 60)

try:
    admin = User.objects.get(username='admin')
    print(f"\n✓ Admin user found: {admin.username}")
    print(f"  Has profile: {hasattr(admin, 'profile')}")
    if hasattr(admin, 'profile'):
        print(f"  User type: {admin.profile.user_type}")
        print(f"  Is admin: {admin.profile.is_admin()}")
    else:
        print("  ⚠ Creating profile...")
        profile = UserProfile.objects.create(user=admin, user_type='admin')
        print(f"  ✓ Profile created with type: {profile.user_type}")
except User.DoesNotExist:
    print("\n✗ Admin user not found")

print("\n" + "-" * 60)

try:
    vendor = User.objects.get(username='vendor')
    print(f"\n✓ Vendor user found: {vendor.username}")
    print(f"  Has profile: {hasattr(vendor, 'profile')}")
    if hasattr(vendor, 'profile'):
        print(f"  User type: {vendor.profile.user_type}")
        print(f"  Is vendor: {vendor.profile.is_vendor()}")
    else:
        print("  ⚠ Creating profile...")
        profile = UserProfile.objects.create(user=vendor, user_type='vendor')
        print(f"  ✓ Profile created with type: {profile.user_type}")
except User.DoesNotExist:
    print("\n✗ Vendor user not found")

print("\n" + "=" * 60)
print("All user profiles checked!")
print("=" * 60)
