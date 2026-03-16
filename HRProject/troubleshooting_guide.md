# Django HR Project Troubleshooting Guide

## Common Errors and Solutions

### 1. TemplateDoesNotExist Errors

**Error Message:**
```
TemplateDoesNotExist at /url/
template_name.html
```

**Cause:**
- Incorrect template names in views
- Templates not following Django naming conventions
- Missing template directories

**Solutions:**
- Ensure view classes use explicit `template_name` attributes
- Follow naming convention: `app_name/model_action.html`
- Check template file locations match URL patterns

**Example Fix:**
```python
class EmpListView(ListView):
    model = Emp
    template_name = 'Employee/emp_list.html'  # Explicit template name
```

### 2. IntegrityError on Project Creation

**Error Message:**
```
IntegrityError: (1452, 'Cannot add or update a child row: a foreign key constraint fails')
```

**Cause:**
- Many-to-many fields included in ModelForm without proper handling
- Attempting to save M2M relationships before the main object exists

**Solutions:**
- Exclude M2M fields from ModelForm
- Handle M2M relationships separately in views
- Use inline formsets for complex relationships

**Example Fix:**
```python
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        exclude = ['employees']  # Exclude M2M field
```

### 3. Crispy Forms Rendering Issues

**Error Message:**
```
'crispy' is not a valid tag or filter
```

**Cause:**
- Incorrect crispy forms configuration
- Missing crispy template pack setting
- Using deprecated crispy filter syntax

**Solutions:**
- Add `CRISPY_TEMPLATE_PACK = 'bootstrap5'` to settings
- Use `{% load crispy_forms_tags %}` instead of filters
- Ensure crispy-bootstrap5 is installed

**Example Fix:**
```python
# settings.py
CRISPY_TEMPLATE_PACK = 'bootstrap5'

# template.html
{% load crispy_forms_tags %}
{{ form|crispy }}
```

### 4. Database Connection Errors

**Error Message:**
```
django.db.utils.OperationalError: (2003, "Can't connect to MySQL server on 'localhost'")
```

**Cause:**
- MySQL server not running
- Incorrect database credentials
- Wrong port number
- Firewall blocking connection

**Solutions:**
- Start MySQL service
- Verify credentials in settings.py
- Check port number (default 3306)
- Ensure MySQL is installed and running

**Example Fix:**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'hrdb',
        'USER': 'root',
        'PASSWORD': 'your_correct_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 5. Migration Errors

**Error Message:**
```
django.db.utils.OperationalError: Table 'hrdb.table_name' doesn't exist
```

**Cause:**
- Migrations not applied
- Database not created
- Migration files corrupted

**Solutions:**
- Run `python manage.py migrate`
- Create database if it doesn't exist
- Reset migrations if necessary

**Commands:**
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Static Files Not Loading

**Error Message:**
- CSS/JS files not loading in browser
- 404 errors for static files

**Cause:**
- DEBUG=True but static files not served in development
- Incorrect STATIC_URL configuration
- Missing static file directories

**Solutions:**
- Ensure static files are in correct directories
- Use `{% load static %}` in templates
- Run `python manage.py collectstatic` for production

**Example:**
```html
{% load static %}
<link rel="stylesheet" href="{% static 'bootstrap/css/bootstrap.min.css' %}">
```

### 7. Import Errors

**Error Message:**
```
ModuleNotFoundError: No module named 'package_name'
```

**Cause:**
- Package not installed
- Virtual environment not activated
- Wrong Python environment

**Solutions:**
- Install missing packages: `pip install package_name`
- Activate virtual environment: `.venv\Scripts\Activate.ps1`
- Check requirements.txt

### 8. URL Resolution Errors

**Error Message:**
```
NoReverseMatch: Reverse for 'url_name' not found
```

**Cause:**
- Incorrect URL names in templates
- Missing URL patterns
- Wrong namespace usage

**Solutions:**
- Check URL names in urls.py
- Use correct URL names in templates
- Include app URLs in main urls.py

**Example:**
```python
# urls.py
path('emp/', views.EmpListView.as_view(), name='emp-list')

# template.html
<a href="{% url 'emp-list' %}">Employees</a>
```

### 9. Form Validation Errors

**Error Message:**
- Form not saving
- Validation errors not displaying

**Cause:**
- Missing form fields
- Incorrect field types
- Validation logic issues

**Solutions:**
- Check form fields match model fields
- Add proper validation
- Handle form errors in templates

**Example:**
```html
{% if form.errors %}
    <div class="alert alert-danger">
        {{ form.errors }}
    </div>
{% endif %}
```

### 10. Server Startup Errors

**Error Message:**
```
Port already in use
```

**Cause:**
- Another process using port 8000
- Previous server not stopped properly

**Solutions:**
- Use different port: `python manage.py runserver 8001`
- Kill process using the port
- Wait for previous server to stop

### 11. Permission Errors

**Error Message:**
```
Permission denied: 'file_path'
```

**Cause:**
- File permissions issues
- Running as wrong user
- Directory access problems

**Solutions:**
- Check file permissions
- Run as administrator if needed
- Ensure write access to project directory

### 12. Python Version Compatibility

**Error Message:**
```
SyntaxError: invalid syntax
```

**Cause:**
- Python version mismatch
- Using Python 3.13 features in 3.11 environment

**Solutions:**
- Check Python version: `python --version`
- Use compatible syntax
- Update Python if necessary

## Development Best Practices

### 1. Always Run Checks
```bash
python manage.py check
```

### 2. Test Migrations
```bash
python manage.py makemigrations --dry-run
python manage.py migrate --dry-run
```

### 3. Validate Templates
- Ensure all templates exist
- Check template syntax
- Verify static file references

### 4. Test Forms
- Test form validation
- Check form rendering
- Verify form submission

### 5. Database Operations
- Backup database before migrations
- Test queries in shell
- Verify data integrity

## Quick Diagnostic Commands

```bash
# Check Django configuration
python manage.py check

# Test database connection
python manage.py dbshell

# List all URLs
python manage.py show_urls

# Check migrations status
python manage.py showmigrations

# Validate templates
python manage.py shell -c "from django.template.loader import get_template; get_template('template.html')"
```

## Emergency Recovery

If everything breaks:
1. Delete virtual environment: `rmdir .venv /s`
2. Delete database: Drop and recreate MySQL database
3. Delete migrations: `rmdir migrations /s` (except __init__.py)
4. Start fresh: Recreate venv, install packages, run migrations

## Getting Help

- Check Django documentation: https://docs.djangoproject.com/
- Search error messages on Stack Overflow
- Review Django release notes for version compatibility
- Check package documentation on PyPI