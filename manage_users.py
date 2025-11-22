#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'expensetracker.settings')
django.setup()

from django.contrib.auth.models import User

# Remove all users
User.objects.all().delete()
print("✓ All users removed")

# Create a test user
test_user = User.objects.create_user(
    username='testuser',
    email='testuser@example.com',
    password='Test@123'
)
print(f"✓ Test user created")
print(f"  Username: {test_user.username}")
print(f"  Email: {test_user.email}")
print(f"  Password: Test@123")
