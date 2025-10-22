# Vendor Dashboard Feature

## Overview
The PastroFarm system now has two separate dashboards:
1. **Admin Dashboard** (📊) - Full system access with comprehensive statistics
2. **Vendor Dashboard** (🏪) - Sales-focused dashboard for vendor users

## User Types

### Administrator
- Full access to all features
- Views Admin Dashboard by default
- Can manage all aspects of the system
- Has access to Django admin panel

### Vendor
- Sales-focused interface
- Views Vendor Dashboard by default
- Can view animals, production, and sales
- Optimized for selling livestock

## Setting Up Users

### Method 1: Using the Setup Script (Easiest)
```bash
cd PastroFarm
python setup_users.py
```
This will guide you through creating an admin and vendor user.

### Method 2: Using Management Command
```bash
# Set existing user as admin
python manage.py set_user_type <username> admin

# Set existing user as vendor
python manage.py set_user_type <username> vendor
```

### Method 3: Through Django Admin
1. Login to Django admin at `/admin/`
2. Go to Users
3. Select a user
4. In the Profile section, set the User Type to either "Administrator" or "Vendor"
5. Save

## Features

### Admin Dashboard
- Complete livestock summary (cows, sheep, goats)
- Production statistics with charts
- Sales and revenue analytics
- Monthly trends
- Status distribution
- Recent animals, production, and sales

### Vendor Dashboard
- **8 Statistics Cards**:
  - Available Animals
  - Completed Sales
  - Pending Sales
  - Total Revenue (highlighted)
  - This Month's Revenue
  - Cows Count
  - Sheep Count
  - Goats Count

- **Sales Trend Chart**: 
  - 6-month sales and revenue trend
  - Dual-axis chart (sales count + revenue)

- **Revenue by Category**:
  - Pie chart showing revenue by animal type
  - Visual breakdown of sales performance

- **Recent Sales Table**:
  - Last 10 sales transactions
  - Animal tag, buyer, price, status

- **Available Animals Table**:
  - Last 10 active animals
  - Tag, category, breed, status

## Sidebar Navigation
The sidebar automatically shows the appropriate dashboard link based on user type:
- Admins see: "📊 Admin Dashboard"
- Vendors see: "🏪 Vendor Dashboard"

## Database Schema

### UserProfile Model
```python
- user (OneToOne with User)
- user_type (choices: 'admin' or 'vendor')
- phone_number (optional)
- address (optional)
- created_at
- updated_at
```

### Automatic Profile Creation
User profiles are automatically created when new users are registered using Django signals.

## URLs
- Admin Dashboard: `/dashboard/`
- Vendor Dashboard: `/vendor-dashboard/`

## Testing
1. Create test users using `setup_users.py`
2. Login as admin (default: admin/admin123) - should see Admin Dashboard
3. Logout and login as vendor (default: vendor/vendor123) - should see Vendor Dashboard
4. Check that sidebar shows correct dashboard link for each user type

## Future Enhancements
- Vendor-specific data filtering (only show vendor's own records)
- Additional vendor permissions and restrictions
- Vendor performance metrics
- Commission calculations
- Multi-vendor support with territory management
