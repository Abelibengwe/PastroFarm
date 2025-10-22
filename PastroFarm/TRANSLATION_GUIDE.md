# Translation Setup Guide for PastroFarm

## What I've Set Up:

1. ✅ Added Django LocaleMiddleware to settings.py
2. ✅ Configured LANGUAGES: English and Swahili
3. ✅ Created locale directory for translations
4. ✅ Updated URLs to use i18n_patterns
5. ✅ Modified language selector to properly switch languages

## Why It's Not Translating Yet:

The translation infrastructure is ready, but you need to:

### 1. Install gettext (Required for Django translations)

**For Windows:**
- Download gettext from: https://mlocati.github.io/articles/gettext-iconv-windows.html
- Install it
- Add to PATH environment variable

**OR use Chocolatey:**
```powershell
choco install gettext
```

### 2. Mark Text for Translation in Templates

Currently, your templates have plain text. You need to mark them for translation:

**Before:**
```html
<h1>Dashboard</h1>
<a href="#">Home</a>
```

**After:**
```html
{% load i18n %}
<h1>{% trans "Dashboard" %}</h1>
<a href="#">{% trans "Home" %}</a>
```

### 3. Generate Translation Files

After marking text, run:
```bash
python manage.py makemessages -l sw
```

This creates: `locale/sw/LC_MESSAGES/django.po`

### 4. Add Swahili Translations

Edit `locale/sw/LC_MESSAGES/django.po`:
```po
msgid "Dashboard"
msgstr "Dashibodi"

msgid "Home"
msgstr "Nyumbani"

msgid "Animals"
msgstr "Wanyama"

msgid "Production"
msgstr "Uzalishaji"

msgid "Sales"
msgstr "Mauzo"
```

### 5. Compile Translations

```bash
python manage.py compilemessages
```

### 6. Restart Server

```bash
python manage.py runserver
```

## Quick Start (Without gettext):

Since gettext isn't installed yet, I recommend:

### Option A: Use JavaScript Translation (Simple, Works Now)

I can create a JavaScript-based translation that doesn't require gettext. This is simpler but less robust.

### Option B: Install gettext and Use Django i18n (Recommended)

Follow the steps above for proper Django internationalization.

## Common Translations for Your Project:

| English | Swahili |
|---------|---------|
| Dashboard | Dashibodi |
| Home | Nyumbani |
| Animals | Wanyama |
| Production | Uzalishaji |
| Sales | Mauzo |
| Login | Ingia |
| Logout | Toka |
| Register | Sajili |
| Livestock | Mifugo |
| Cattle/Cow | Ng'ombe |
| Sheep | Kondoo |
| Goat | Mbuzi |
| Add | Ongeza |
| Edit | Hariri |
| Delete | Futa |
| Save | Hifadhi |
| Cancel | Ghairi |
| Search | Tafuta |
| Filter | Chuja |
| Date | Tarehe |
| Name | Jina |
| Age | Umri |
| Weight | Uzito |
| Status | Hali |
| Healthy | Mzima |
| Total | Jumla |
| Price | Bei |

## Current Status:

✅ Language selector is visible and functional
✅ Django i18n infrastructure is configured
⏳ Waiting for gettext installation
⏳ Templates need {% trans %} tags
⏳ Translation files need to be created

## Next Steps:

Choose one of these paths:
1. Install gettext and follow the full Django i18n setup
2. Let me create a JavaScript-based translation system (simpler, immediate)

Let me know which approach you prefer!
