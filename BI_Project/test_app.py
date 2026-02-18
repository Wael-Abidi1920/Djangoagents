#!/usr/bin/env python
import os
import sys
import django

# Add current directory to path
sys.path.insert(0, os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'BI_Project.settings')
django.setup()

from django.test import Client
from django.core.exceptions import ImproperlyConfigured

client = Client()

# Test basic request
try:
    print("Testing GET /")
    response = client.get('/')
    print(f"Status: {response.status_code}")
    if response.status_code != 200:
        print("Response content:")
        print(response.content.decode('utf-8', errors='ignore')[:1000])
except Exception as e:
    print(f"Error on /: {e}")
    import traceback
    traceback.print_exc()

# Test API endpoints
try:
    print("\nTesting GET /api/sales/")
    response = client.get('/api/sales/')
    print(f"Status: {response.status_code}")
    if response.status_code != 200:
        print("Response content:")
        print(response.content.decode('utf-8', errors='ignore')[:1000])
except Exception as e:
    print(f"Error on /api/sales/: {e}")
    import traceback
    traceback.print_exc()

print("\nTests complete!")
