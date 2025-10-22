# 🎯 Category-Specific Dropdown Filter

## ✅ Feature Implemented

The **category dropdown** now shows only the relevant animal type based on context:

- 🐄 **Register New Cow** → Dropdown shows only "Cow"
- 🐑 **Register New Sheep** → Dropdown shows only "Sheep"  
- 🐐 **Register New Goat** → Dropdown shows only "Goat"
- ✏️ **Edit Animal** → Dropdown shows only the animal's current category (locked)
- ➕ **Register New Animal** (generic) → Dropdown shows all categories

---

## 🎯 How It Works

### **Scenario 1: Register Cow from Filtered List**

```
Step 1: Filter by Cow
URL: /animals/?category=cow
Action: Click "Register New Cow"

Step 2: Registration Form Opens
URL: /animals/create/?category=cow
Category Dropdown: Shows ONLY "Cow" ✓
Background: Cow image
Title: 🐄 Register New Cow
```

**Before:**
```html
<select name="category">
    <option value="">-- Select Category --</option>
    <option value="cow">Cow</option>
    <option value="sheep">Sheep</option>    ← User could select wrong type
    <option value="goat">Goat</option>      ← User could select wrong type
</select>
```

**After:**
```html
<select name="category">
    <option value="">-- Select Category --</option>
    <option value="cow" selected>Cow</option>  ← ONLY option available
</select>
```

---

### **Scenario 2: Register Sheep from Filtered List**

```
Step 1: Filter by Sheep
URL: /animals/?category=sheep
Action: Click "Register New Sheep"

Step 2: Registration Form Opens
URL: /animals/create/?category=sheep
Category Dropdown: Shows ONLY "Sheep" ✓
Background: Sheep image
Title: 🐑 Register New Sheep
```

**Dropdown:**
```html
<select name="category">
    <option value="">-- Select Category --</option>
    <option value="sheep" selected>Sheep</option>  ← ONLY option
</select>
```

---

### **Scenario 3: Register Goat from Filtered List**

```
Step 1: Filter by Goat
URL: /animals/?category=goat
Action: Click "Register New Goat"

Step 2: Registration Form Opens
URL: /animals/create/?category=goat
Category Dropdown: Shows ONLY "Goat" ✓
Background: Goat image
Title: 🐐 Register New Goat
```

**Dropdown:**
```html
<select name="category">
    <option value="">-- Select Category --</option>
    <option value="goat" selected>Goat</option>  ← ONLY option
</select>
```

---

### **Scenario 4: Edit Existing Animal**

```
Step 1: View Animal Details
Animal: COW-001 (Category: Cow)
Action: Click "Edit"

Step 2: Edit Form Opens
URL: /animals/edit/1/
Category Dropdown: Shows ONLY "Cow" ✓
Background: Cow image
Purpose: Prevents accidental category changes
```

**Dropdown (Locked to Current Category):**
```html
<select name="category">
    <option value="">-- Select Category --</option>
    <option value="cow" selected>Cow</option>  ← Can't change to sheep/goat
</select>
```

---

### **Scenario 5: Generic Registration (No Filter)**

```
Step 1: Navigate Directly
URL: /animals/create/
Action: Manual URL or generic button

Step 2: Registration Form Opens
Category Dropdown: Shows ALL categories ✓
Background: None (plain)
Title: ➕ Register New Animal
```

**Dropdown (All Options):**
```html
<select name="category">
    <option value="">-- Select Category --</option>
    <option value="cow">Cow</option>       ← All options
    <option value="sheep">Sheep</option>   ← available
    <option value="goat">Goat</option>     ← for selection
</select>
```

---

## 🔧 Technical Implementation

### **Modified: `livestock/views.py`**

#### **1. `animal_create` View (New Registration):**

```python
@login_required
def animal_create(request):
    """Create a new animal"""
    # Get pre-selected category from URL parameter
    preselected_category = request.GET.get('category', '')
    
    if request.method == 'POST':
        # ... save logic ...
    
    # 🎯 FILTER CATEGORY CHOICES
    if preselected_category:
        # Show only the preselected category
        category_choices = [choice for choice in Animal.ANIMAL_CATEGORY_CHOICES 
                          if choice[0] == preselected_category]
    else:
        # Show all categories (generic registration)
        category_choices = Animal.ANIMAL_CATEGORY_CHOICES
    
    context = {
        'category_choices': category_choices,  # ← Filtered choices
        'gender_choices': Animal.GENDER_CHOICES,
        'status_choices': Animal.STATUS_CHOICES,
        'preselected_category': preselected_category,
    }
    return render(request, 'livestock/animal_form.html', context)
```

**Logic:**
- ✅ If `?category=cow` in URL → Show only "Cow"
- ✅ If `?category=sheep` in URL → Show only "Sheep"
- ✅ If `?category=goat` in URL → Show only "Goat"
- ✅ If no `?category` parameter → Show all categories

---

#### **2. `animal_edit` View (Edit Existing):**

```python
@login_required
def animal_edit(request, pk):
    """Edit an existing animal"""
    animal = get_object_or_404(Animal, pk=pk)
    
    if request.method == 'POST':
        # ... update logic ...
    
    # 🎯 LOCK CATEGORY TO CURRENT VALUE
    # When editing, show only the animal's current category
    category_choices = [choice for choice in Animal.ANIMAL_CATEGORY_CHOICES 
                      if choice[0] == animal.category]
    
    context = {
        'animal': animal,
        'category_choices': category_choices,  # ← Only current category
        'gender_choices': Animal.GENDER_CHOICES,
        'status_choices': Animal.STATUS_CHOICES,
        'is_edit': True,
    }
    return render(request, 'livestock/animal_form.html', context)
```

**Logic:**
- ✅ Editing COW-001 → Dropdown shows only "Cow"
- ✅ Editing SHEEP-002 → Dropdown shows only "Sheep"
- ✅ Editing GOAT-003 → Dropdown shows only "Goat"
- ✅ Prevents accidental category changes during edit

---

## 📊 Comparison Table

| **Scenario** | **URL** | **Dropdown Options** | **Behavior** |
|-------------|---------|---------------------|-------------|
| **Register Cow** | `/animals/create/?category=cow` | Only "Cow" | ✅ Locked to Cow |
| **Register Sheep** | `/animals/create/?category=sheep` | Only "Sheep" | ✅ Locked to Sheep |
| **Register Goat** | `/animals/create/?category=goat` | Only "Goat" | ✅ Locked to Goat |
| **Register Generic** | `/animals/create/` | All (Cow, Sheep, Goat) | ✅ User chooses |
| **Edit Cow** | `/animals/edit/1/` | Only "Cow" | ✅ Locked to current category |
| **Edit Sheep** | `/animals/edit/2/` | Only "Sheep" | ✅ Locked to current category |
| **Edit Goat** | `/animals/edit/3/` | Only "Goat" | ✅ Locked to current category |

---

## ✨ Benefits

### **1. Data Consistency:**
✅ Users can't accidentally register a sheep when they meant to register a cow  
✅ Category stays aligned with filtered context  
✅ Reduces data entry errors  

### **2. Better User Experience:**
✅ Simplified dropdown (no unnecessary options)  
✅ Clear intent (registering specific animal type)  
✅ Faster data entry (category already selected)  

### **3. Logical Flow:**
✅ Filter Cows → Register Cow → Category locked to Cow  
✅ Filter Sheep → Register Sheep → Category locked to Sheep  
✅ Consistent with page context and background image  

### **4. Edit Protection:**
✅ Prevents accidental category changes during editing  
✅ Category is locked to animal's current type  
✅ Maintains data integrity  

---

## 🎨 Visual Examples

### **Example 1: Register Cow from Filtered List**

```
┌──────────────────────────────────────┐
│  Filter Animals:                     │
│  Category: [Cow ✓] [Filter]         │
└──────────────────────────────────────┘

[COW BACKGROUND IMAGE]

┌──────────────────────────────────────┐
│  🐄 Register New Cow                 │
├──────────────────────────────────────┤
│                                      │
│  Tag Number: [________]              │
│  Name: [________]                    │
│                                      │
│  Category: [-- Select Category --▼]  │ ← Click dropdown
│                                      │
└──────────────────────────────────────┘

Dropdown opens:
┌──────────────────────────────────┐
│ -- Select Category --            │
│ ✓ Cow                            │  ← ONLY option!
└──────────────────────────────────┘
(No Sheep, No Goat options visible)
```

---

### **Example 2: Register Sheep from Filtered List**

```
┌──────────────────────────────────────┐
│  Filter Animals:                     │
│  Category: [Sheep ✓] [Filter]       │
└──────────────────────────────────────┘

[SHEEP BACKGROUND IMAGE]

┌──────────────────────────────────────┐
│  🐑 Register New Sheep               │
├──────────────────────────────────────┤
│                                      │
│  Category: [-- Select Category --▼]  │ ← Click dropdown
│                                      │
└──────────────────────────────────────┘

Dropdown opens:
┌──────────────────────────────────┐
│ -- Select Category --            │
│ ✓ Sheep                          │  ← ONLY option!
└──────────────────────────────────┘
(No Cow, No Goat options visible)
```

---

### **Example 3: Generic Registration (All Options)**

```
URL: /animals/create/
(No category parameter)

┌──────────────────────────────────────┐
│  ➕ Register New Animal              │
├──────────────────────────────────────┤
│                                      │
│  Category: [-- Select Category --▼]  │ ← Click dropdown
│                                      │
└──────────────────────────────────────┘

Dropdown opens:
┌──────────────────────────────────┐
│ -- Select Category --            │
│   Cow                            │  ← All options
│   Sheep                          │  ← available
│   Goat                           │  ← for user
└──────────────────────────────────┘
(User can choose any category)
```

---

### **Example 4: Edit Existing Cow (Locked)**

```
Animal: COW-001
Action: Click "Edit"

[COW BACKGROUND IMAGE]

┌──────────────────────────────────────┐
│  ✏️ Edit Animal: COW-001             │
├──────────────────────────────────────┤
│                                      │
│  Tag Number: [COW-001]               │
│  Name: [Bessie]                      │
│                                      │
│  Category: [-- Select Category --▼]  │ ← Click dropdown
│                                      │
└──────────────────────────────────────┘

Dropdown opens:
┌──────────────────────────────────┐
│ -- Select Category --            │
│ ✓ Cow                            │  ← LOCKED! Can't change
└──────────────────────────────────┘
(Can't accidentally change cow to sheep)
```

---

## 🧪 Testing Guide

### **Test 1: Register Cow with Filtered Dropdown**

1. Navigate to: `http://127.0.0.1:8000/animals/`
2. Select **"Cow"** from filter → Click **"Filter"**
3. See: Cow background on list page
4. Click: **"Register New Cow"** button
5. **Verify Dropdown:**
   - ✅ Open category dropdown
   - ✅ Should show ONLY "Cow" option
   - ✅ No "Sheep" or "Goat" options visible
   - ✅ "Cow" is pre-selected

### **Test 2: Register Sheep with Filtered Dropdown**

1. Navigate to: `http://127.0.0.1:8000/animals/?category=sheep`
2. Click: **"Register New Sheep"** button
3. **Verify Dropdown:**
   - ✅ Open category dropdown
   - ✅ Should show ONLY "Sheep" option
   - ✅ No "Cow" or "Goat" options visible

### **Test 3: Register Goat with Filtered Dropdown**

1. Navigate to: `http://127.0.0.1:8000/animals/?category=goat`
2. Click: **"Register New Goat"** button
3. **Verify Dropdown:**
   - ✅ Open category dropdown
   - ✅ Should show ONLY "Goat" option
   - ✅ No "Cow" or "Sheep" options visible

### **Test 4: Generic Registration (All Options)**

1. Navigate to: `http://127.0.0.1:8000/animals/create/`
2. **Verify Dropdown:**
   - ✅ Open category dropdown
   - ✅ Should show ALL options: Cow, Sheep, Goat
   - ✅ No pre-selection
   - ✅ User can choose any category

### **Test 5: Edit Existing Animal (Locked Category)**

1. Navigate to an existing cow's detail page
2. Click **"Edit"** button
3. **Verify Dropdown:**
   - ✅ Open category dropdown
   - ✅ Should show ONLY "Cow" option
   - ✅ "Cow" is pre-selected
   - ✅ Can't change to other categories

---

## 📋 Code Changes Summary

### **File Modified:**
- ✅ `livestock/views.py`

### **Functions Updated:**

#### **1. `animal_create` Function:**
```python
# Added category filtering logic
if preselected_category:
    category_choices = [choice for choice in Animal.ANIMAL_CATEGORY_CHOICES 
                      if choice[0] == preselected_category]
else:
    category_choices = Animal.ANIMAL_CATEGORY_CHOICES
```

#### **2. `animal_edit` Function:**
```python
# Added category locking logic
category_choices = [choice for choice in Animal.ANIMAL_CATEGORY_CHOICES 
                  if choice[0] == animal.category]
```

---

## 🎯 Summary

**Feature:** Category dropdown shows only relevant animal types  
**New Registration:** Shows only the preselected category from URL  
**Edit Mode:** Shows only the animal's current category (locked)  
**Generic Registration:** Shows all categories (no URL parameter)  
**Benefit:** Prevents data entry errors, improves UX, maintains consistency  
**Status:** ✅ Fully implemented!

---

## 🚀 To Test

1. **Refresh:** `Ctrl + F5`
2. **Filter:** Select "Cow" → Click "Filter"
3. **Register:** Click "Register New Cow"
4. **Check Dropdown:** Open category dropdown
5. **Verify:** Should show ONLY "Cow" option! 🐄

**The category dropdown is now context-aware and shows only relevant options!** 🎯✨
