"""
Pytest configuration for Django project.
"""

import os
import sys
import django
from pathlib import Path

# Add the django_project directory to the Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Set the Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_project.settings")

# Configure Django
django.setup()
