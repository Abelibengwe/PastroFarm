# 🐄 Cow Purpose Categories: Dairy, Beef & Dual Purpose

## ✅ Feature Implemented

Cows can now be categorized by **purpose**:
- 🥛 **Dairy (Milk Production)** - Cows raised primarily for milk
- 🥩 **Beef (Meat Production)** - Cows raised primarily for meat
- 🥛🥩 **Dual Purpose (Milk & Meat)** - Cows raised for both milk and meat

---

## 🎯 How It Works

### **When Registering a Cow:**

```
Step 1: Select "Cow" as Category
↓
Step 2: Purpose Field Appears Automatically!
Purpose Options:
  - Dairy (Milk Production)
  - Beef (Meat Production)
  - Dual Purpose (Milk & Meat)
↓
Step 3: Select the Purpose
↓
Step 4: Complete Registration
```

### **When Registering Sheep or Goat:**
- Purpose field is **hidden** (only applies to cows)
- No purpose selection needed

---

## 🎨 Visual Example

### **Registering a Dairy Cow:**

```
[COW BACKGROUND IMAGE]

┌────────────────────────────────────────┐
│  🐄 Register New Cow                   │
├────────────────────────────────────────┤
│                                        │
│  📋 Basic Information                  │
│                                        │
│  Tag Number: [________]                │
│  Name: [________]                      │
│                                        │
│  Category: [Cow ▼]                     │
│                                        │
│  ⭐ Purpose: [-- Select Purpose -- ▼]  │ ← NEW FIELD!
│    Options:                            │
│    - Dairy (Milk Production)           │ ← Select this
│    - Beef (Meat Production)            │
│    - Dual Purpose (Milk & Meat)        │
│                                        │
│  Breed: [Holstein]                     │
│  Gender: [Female ▼]                    │
│                                        │
│  [Cancel]  [Register Animal]           │
└────────────────────────────────────────┘
```

---

### **Registering a Beef Cow:**

```
┌────────────────────────────────────────┐
│  🐄 Register New Cow                   │
├────────────────────────────────────────┤
│                                        │
│  Category: [Cow ▼]                     │
│                                        │
│  Purpose: [-- Select Purpose -- ▼]     │
│    - Dairy (Milk Production)           │
│    - Beef (Meat Production)            │ ← Select this
│    - Dual Purpose (Milk & Meat)        │
│                                        │
│  Breed: [Angus]                        │
│  Gender: [Male ▼]                      │
│                                        │
└────────────────────────────────────────┘
```

---

### **Registering a Dual Purpose Cow:**

```
┌────────────────────────────────────────┐
│  🐄 Register New Cow                   │
├────────────────────────────────────────┤
│                                        │
│  Category: [Cow ▼]                     │
│                                        │
│  Purpose: [-- Select Purpose -- ▼]     │
│    - Dairy (Milk Production)           │
│    - Beef (Meat Production)            │
│    - Dual Purpose (Milk & Meat)        │ ← Select this
│                                        │
│  Breed: [Simmental]                    │
│  Gender: [Female ▼]                    │
│                                        │
└────────────────────────────────────────┘
```

---

### **Registering a Sheep (No Purpose Field):**

```
[SHEEP BACKGROUND IMAGE]

┌────────────────────────────────────────┐
│  🐑 Register New Sheep                 │
├────────────────────────────────────────┤
│                                        │
│  Category: [Sheep ▼]                   │
│                                        │
│  (No Purpose Field)                    │ ← Hidden!
│                                        │
│  Breed: [Dorper]                       │
│  Gender: [Female ▼]                    │
│                                        │
└────────────────────────────────────────┘
```

---

## 📊 Cow Purpose Categories Explained

| Purpose | Icon | Description | Typical Breeds | Primary Output |
|---------|------|-------------|----------------|---------------|
| **Dairy** | 🥛 | Raised for milk production | Holstein, Jersey, Guernsey | Milk, Dairy Products |
| **Beef** | 🥩 | Raised for meat production | Angus, Hereford, Charolais | Meat, Beef Products |
| **Dual Purpose** | 🥛🥩 | Raised for both milk & meat | Simmental, Red Poll, Dexter | Milk + Meat |

---

## 🎯 Purpose Field Behavior

### **Automatic Show/Hide:**

#### **1. When Category = Cow:**
```javascript
Category: Cow selected
↓
Purpose Field: SHOWS (required)
User Must Select: Dairy, Beef, or Dual Purpose
```

#### **2. When Category = Sheep or Goat:**
```javascript
Category: Sheep/Goat selected
↓
Purpose Field: HIDDEN (not required)
Purpose Value: Cleared automatically
```

#### **3. When Switching Categories:**
```javascript
Step 1: Select "Cow"
Purpose Field: Shows

Step 2: User selects "Dairy"

Step 3: User changes to "Sheep"
Purpose Field: Hides automatically
Purpose Value: Cleared (becomes empty)

Step 4: User changes back to "Cow"
Purpose Field: Shows again
Purpose Value: Empty (user must reselect)
```

---

## 🔧 Technical Implementation

### **1. Database Model (models.py):**

```python
class Animal(models.Model):
    # Existing fields
    category = models.CharField(max_length=20, choices=ANIMAL_CATEGORY_CHOICES)
    
    # NEW: Purpose/Subcategory choices for cows
    COW_PURPOSE_CHOICES = [
        ('dairy', 'Dairy (Milk Production)'),
        ('beef', 'Beef (Meat Production)'),
        ('dual', 'Dual Purpose (Milk & Meat)'),
    ]
    
    # NEW: Purpose field (optional, only for cows)
    purpose = models.CharField(
        max_length=20, 
        choices=COW_PURPOSE_CHOICES, 
        blank=True, 
        null=True, 
        help_text="Purpose for cows: Dairy, Beef, or Dual Purpose"
    )
    
    breed = models.CharField(max_length=100)
    # ... other fields
```

**Field Properties:**
- `blank=True, null=True` → Optional (not all animals need it)
- Only applies to cows
- Stored in database as: 'dairy', 'beef', or 'dual'
- Displayed as: "Dairy (Milk Production)", "Beef (Meat Production)", "Dual Purpose (Milk & Meat)"

---

### **2. View Updates (views.py):**

#### **animal_create View:**
```python
@login_required
def animal_create(request):
    if request.method == 'POST':
        animal = Animal(
            category=request.POST.get('category'),
            purpose=request.POST.get('purpose', None),  # ← NEW
            breed=request.POST.get('breed'),
            # ... other fields
        )
        animal.save()
    
    context = {
        'purpose_choices': Animal.COW_PURPOSE_CHOICES,  # ← NEW
        'category_choices': category_choices,
        # ... other choices
    }
    return render(request, 'livestock/animal_form.html', context)
```

#### **animal_edit View:**
```python
@login_required
def animal_edit(request, pk):
    animal = get_object_or_404(Animal, pk=pk)
    
    if request.method == 'POST':
        animal.purpose = request.POST.get('purpose', None)  # ← NEW
        animal.save()
    
    context = {
        'animal': animal,
        'purpose_choices': Animal.COW_PURPOSE_CHOICES,  # ← NEW
        # ... other choices
    }
    return render(request, 'livestock/animal_form.html', context)
```

---

### **3. Template (animal_form.html):**

```html
<!-- Purpose field - only shown for cows -->
<div class="form-group" id="purpose-field" style="display: none;">
    <label for="purpose">
        <span>Purpose</span>
        <span class="required">*</span>
    </label>
    <select id="purpose" name="purpose">
        <option value="">-- Select Purpose --</option>
        {% for value, label in purpose_choices %}
            <option value="{{ value }}" 
                {% if is_edit and animal.purpose == value %}selected{% endif %}>
                {{ label }}
            </option>
        {% endfor %}
    </select>
    <span class="help-text">Dairy, Beef, or Dual Purpose</span>
</div>
```

**Initial State:**
- Field is hidden by default (`display: none`)
- JavaScript shows/hides based on category selection

---

### **4. JavaScript Logic:**

```javascript
document.addEventListener('DOMContentLoaded', function() {
    const categoryField = document.getElementById('category');
    const purposeField = document.getElementById('purpose-field');
    const purposeSelect = document.getElementById('purpose');
    
    function togglePurposeField() {
        if (categoryField.value === 'cow') {
            // Show purpose field for cows
            purposeField.style.display = 'block';
            purposeSelect.setAttribute('required', 'required');
        } else {
            // Hide purpose field for sheep/goat
            purposeField.style.display = 'none';
            purposeSelect.removeAttribute('required');
            purposeSelect.value = ''; // Clear selection
        }
    }
    
    // Check on page load
    togglePurposeField();
    
    // Check when category changes
    categoryField.addEventListener('change', togglePurposeField);
});
```

**Logic Flow:**
1. Page loads → Check category → Show/hide purpose field
2. User changes category → Trigger function → Show/hide purpose field
3. If cow selected → Show field + make required
4. If sheep/goat selected → Hide field + remove requirement + clear value

---

## 📋 Database Migration

### **Migration Created:**
```
livestock/migrations/0003_animal_purpose.py
+ Add field purpose to animal
```

### **Migration Commands:**
```bash
python manage.py makemigrations
# Output: Created 0003_animal_purpose.py

python manage.py migrate
# Output: Applying livestock.0003_animal_purpose... OK
```

**What Changed in Database:**
- New column: `purpose` (VARCHAR, nullable)
- Values: 'dairy', 'beef', 'dual', or NULL
- Existing records: purpose = NULL (can be updated later)

---

## 🧪 Testing Guide

### **Test 1: Register Dairy Cow**

1. Navigate to: `http://127.0.0.1:8000/animals/create/?category=cow`
2. Form opens with "🐄 Register New Cow"
3. **Verify Purpose Field:**
   - ✅ Purpose field is visible
   - ✅ Shows "-- Select Purpose --" placeholder
   - ✅ Options: Dairy, Beef, Dual Purpose
   - ✅ Field is required (can't submit without selecting)

4. **Fill Form:**
   - Tag Number: `COW-DAIRY-001`
   - Name: `Bessie`
   - Category: `Cow` (already selected)
   - **Purpose: Select "Dairy (Milk Production)"**
   - Breed: `Holstein`
   - Gender: `Female`
   - Date of Birth: `2023-01-15`
   - Weight: `500`
   - Source: `Local Farm`
   - Acquisition Date: `2023-06-01`

5. Click **"Register Animal"**
6. **Verify Success:**
   - ✅ Cow registered successfully
   - ✅ Purpose saved: Dairy

---

### **Test 2: Register Beef Cow**

1. Navigate to cow registration form
2. **Select Purpose:**
   - Purpose: **"Beef (Meat Production)"**
   - Breed: `Angus`
   - Gender: `Male`

3. Submit form
4. **Verify:**
   - ✅ Beef cow registered
   - ✅ Purpose: Beef

---

### **Test 3: Register Dual Purpose Cow**

1. Navigate to cow registration form
2. **Select Purpose:**
   - Purpose: **"Dual Purpose (Milk & Meat)"**
   - Breed: `Simmental`
   - Gender: `Female`

3. Submit form
4. **Verify:**
   - ✅ Dual purpose cow registered
   - ✅ Purpose: Dual

---

### **Test 4: Purpose Field Hides for Sheep**

1. Navigate to: `http://127.0.0.1:8000/animals/create/`
2. Select Category: **"Sheep"**
3. **Verify:**
   - ✅ Purpose field is NOT visible
   - ✅ No purpose selection needed
   - ✅ Form can be submitted without purpose

---

### **Test 5: Category Switching**

1. Navigate to generic registration: `http://127.0.0.1:8000/animals/create/`
2. **Step-by-step:**
   - Select Category: `Cow`
   - **Verify:** Purpose field appears
   - Select Purpose: `Dairy`
   - Change Category to: `Sheep`
   - **Verify:** Purpose field disappears
   - Change Category back to: `Cow`
   - **Verify:** Purpose field appears again (but empty)

---

### **Test 6: Edit Existing Cow**

1. View an existing cow's detail page
2. Click **"Edit"** button
3. **Verify:**
   - ✅ Purpose field is visible
   - ✅ Current purpose is pre-selected
   - ✅ Can change purpose if needed

4. Change purpose (e.g., Dairy → Beef)
5. Save changes
6. **Verify:**
   - ✅ Purpose updated successfully

---

## 📊 Example Cow Records

### **Dairy Cow Example:**
```
Tag Number: COW-DAIRY-001
Name: Bessie
Category: Cow
Purpose: Dairy (Milk Production)  ← NEW
Breed: Holstein
Gender: Female
Weight: 500 kg
Status: Active
```

### **Beef Cow Example:**
```
Tag Number: COW-BEEF-001
Name: Angus
Category: Cow
Purpose: Beef (Meat Production)  ← NEW
Breed: Angus
Gender: Male
Weight: 650 kg
Status: Active
```

### **Dual Purpose Cow Example:**
```
Tag Number: COW-DUAL-001
Name: Rosie
Category: Cow
Purpose: Dual Purpose (Milk & Meat)  ← NEW
Breed: Simmental
Gender: Female
Weight: 550 kg
Status: Active
```

### **Sheep Example (No Purpose):**
```
Tag Number: SHEEP-001
Name: Dolly
Category: Sheep
Purpose: (none)  ← Not applicable
Breed: Dorper
Gender: Female
Weight: 50 kg
Status: Active
```

---

## ✨ Benefits

### **1. Better Cow Classification:**
✅ Clearly identify milk vs meat vs dual-purpose cows  
✅ Easier to track production types  
✅ Better farm management  

### **2. Data Organization:**
✅ Filter/search by purpose in the future  
✅ Generate purpose-specific reports  
✅ Track dairy vs beef inventory separately  

### **3. Production Planning:**
✅ Know how many dairy cows for milk production  
✅ Know how many beef cows for meat production  
✅ Plan resources accordingly  

### **4. Breeding Management:**
✅ Match breeding programs to purpose  
✅ Select appropriate sires/dams  
✅ Maintain breed standards for specific purposes  

---

## 🔮 Future Enhancements

### **Potential Additions:**

1. **Purpose-Based Filtering:**
   - Filter animals list by purpose
   - Show only dairy cows, only beef cows, etc.

2. **Purpose-Specific Reports:**
   - Total dairy cows report
   - Total beef cows report
   - Milk production tracking (dairy only)
   - Weight gain tracking (beef only)

3. **Purpose Icons:**
   - 🥛 icon for dairy cows
   - 🥩 icon for beef cows
   - 🥛🥩 icon for dual-purpose cows

4. **Purpose-Based Background Images:**
   - Dairy cow image for dairy cows
   - Beef cow image for beef cows

5. **Sheep/Goat Purposes:**
   - Add purpose options for sheep (wool, meat, dual)
   - Add purpose options for goats (dairy, meat, fiber)

---

## 📋 Files Modified

1. ✅ **`livestock/models.py`**
   - Added `COW_PURPOSE_CHOICES`
   - Added `purpose` field to Animal model

2. ✅ **`livestock/views.py`**
   - Updated `animal_create` to handle purpose
   - Updated `animal_edit` to handle purpose
   - Added `purpose_choices` to context

3. ✅ **`livestock/templates/livestock/animal_form.html`**
   - Added purpose field HTML
   - Added JavaScript to show/hide field
   - Made field required for cows only

4. ✅ **`livestock/migrations/0003_animal_purpose.py`**
   - Database migration to add purpose column

---

## 🎯 Summary

**Feature:** Cow purpose categories (Dairy, Beef, Dual Purpose)  
**Field:** Purpose dropdown (only shows for cows)  
**Options:** Dairy (Milk), Beef (Meat), Dual Purpose (Both)  
**Behavior:** Auto-shows for cows, auto-hides for sheep/goat  
**Database:** New optional field with 3 choices  
**Status:** ✅ Fully implemented and migrated!

---

## 🚀 Quick Test

1. **Refresh:** `Ctrl + F5`
2. **Register Cow:** `http://127.0.0.1:8000/animals/create/?category=cow`
3. **Check:** Purpose field should appear below Category
4. **Select:** Choose "Dairy (Milk Production)" or "Beef (Meat Production)"
5. **Submit:** Register the cow with purpose!

**Cows can now be categorized by their purpose: Dairy, Beef, or Dual Purpose!** 🐄🥛🥩
