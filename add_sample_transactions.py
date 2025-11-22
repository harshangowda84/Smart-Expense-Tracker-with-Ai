#!/usr/bin/env python
import os
import django
from datetime import datetime, timedelta
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'expensetracker.settings')
django.setup()

from django.contrib.auth.models import User
from expenses.models import Expense

# Get the test user
user = User.objects.filter(username='testuser').first()

if not user:
    print("❌ Test user not found. Please create a test user first.")
    exit(1)

# Sample transactions data
transactions = [
    {'amount': 500, 'category': 'Food', 'description': 'Lunch at restaurant'},
    {'amount': 1500, 'category': 'Groceries', 'description': 'Weekly groceries'},
    {'amount': 300, 'category': 'Transport', 'description': 'Uber ride'},
    {'amount': 2000, 'category': 'Entertainment', 'description': 'Movie tickets and dinner'},
    {'amount': 800, 'category': 'Utilities', 'description': 'Electric bill'},
    {'amount': 450, 'category': 'Food', 'description': 'Coffee and snacks'},
    {'amount': 1200, 'category': 'Shopping', 'description': 'Clothes shopping'},
    {'amount': 600, 'category': 'Health', 'description': 'Pharmacy medicines'},
    {'amount': 350, 'category': 'Transport', 'description': 'Fuel'},
    {'amount': 900, 'category': 'Entertainment', 'description': 'Gaming subscription'},
]

# Add transactions with dates spread across last 10 days
base_date = datetime.now()
for i, trans in enumerate(transactions):
    expense = Expense.objects.create(
        owner=user,
        amount=trans['amount'],
        category=trans['category'],
        description=trans['description'],
        date=base_date - timedelta(days=i)
    )
    print(f"✓ Added: {trans['description']} - ₹{trans['amount']} ({trans['category']})")

print(f"\n✅ Successfully added {len(transactions)} transactions!")
