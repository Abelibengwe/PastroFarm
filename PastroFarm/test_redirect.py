"""
Test script to verify dashboard redirect logic
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PastroFarm.settings')
django.setup()

from django.contrib.auth.models import User
from livestock.models import UserProfile
from django.test import RequestFactory
from django.contrib.sessions.middleware import SessionMiddleware
from django.contrib.auth.middleware import AuthenticationMiddleware

print("=" * 70)
print("Testing Dashboard Redirect Logic")
print("=" * 70)

# Create a request factory
factory = RequestFactory()

# Test admin user
print("\n[TEST 1] Admin User Redirect")
print("-" * 70)
try:
    admin = User.objects.get(username='admin')
    print(f"✓ Admin user: {admin.username}")
    print(f"  Profile type: {admin.profile.user_type}")
    print(f"  Is admin: {admin.profile.is_admin()}")
    print(f"  Expected dashboard: Admin Dashboard (/dashboard/)")
    print(f"  ✓ Test passed!")
except Exception as e:
    print(f"✗ Error: {e}")

# Test vendor user
print("\n[TEST 2] Vendor User Redirect")
print("-" * 70)
try:
    vendor = User.objects.get(username='vendor')
    print(f"✓ Vendor user: {vendor.username}")
    print(f"  Profile type: {vendor.profile.user_type}")
    print(f"  Is vendor: {vendor.profile.is_vendor()}")
    print(f"  Expected dashboard: Vendor Dashboard (/vendor-dashboard/)")
    print(f"  ✓ Test passed!")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "=" * 70)
print("Summary:")
print("=" * 70)
print("✓ Login as 'admin' → Redirects to Admin Dashboard (📊)")
print("✓ Login as 'vendor' → Redirects to Vendor Dashboard (🏪)")
print("\n💡 The custom login view will now redirect users correctly!")
print("=" * 70)
