# Django HR Project Deployment Guide for Comlab

## Prerequisites
- Python 3.11.6 installed on comlab
- MySQL server running on comlab
- Project folder copied to comlab

## Step-by-Step Deployment Instructions

### 1. Navigate to Project Directory
Open PowerShell and navigate to your project folder:
```
cd C:\path\to\your\HRProject
```

### 2. Create Virtual Environment
Create a Python virtual environment:
```
python -m venv .venv
```

### 3. Activate Virtual Environment
Activate the virtual environment:
```
.venv\Scripts\Activate.ps1
```

### 4. Install Required Packages
Install Django and other dependencies:
```
pip install django==5.2.10
pip install django-crispy-forms==2.5
pip install crispy-bootstrap5==2025.6
pip install mysqlclient==2.2.8
```

### 5. Configure Database (if needed)
If your MySQL setup on comlab is different, update `Main/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'hrdb',  # Your database name
        'USER': 'root',  # Your MySQL username
        'PASSWORD': 'your_password',  # Your MySQL password
        'HOST': 'localhost',  # Usually localhost
        'PORT': '3306',  # Default MySQL port (change if different)
    }
}
```

### 6. Run Database Migrations
Apply database migrations:
```
python manage.py makemigrations
python manage.py migrate
```

### 7. Run Django Checks
Verify everything is configured correctly:
```
python manage.py check
```

### 8. Start Development Server
Run the Django development server:
```
python manage.py runserver
```

### 9. Access the Application
Open your browser and go to: `http://127.0.0.1:8000/`

## Testing the Application
- Navigate to the employee and department CRUD pages
- Test creating, reading, updating, and deleting records
- Verify project and assignment functionality works

## Troubleshooting
- If you encounter MySQL connection errors, verify your database credentials in `settings.py`
- Ensure MySQL service is running
- Check that all required packages are installed
- If port 8000 is in use, specify a different port: `python manage.py runserver 8001`

## Notes
- This guide assumes MySQL is already set up on comlab
- The virtual environment keeps dependencies isolated
- All CRUD operations for employees, departments, projects, and assignments should work
- Bootstrap 5 styling is applied for a professional UI