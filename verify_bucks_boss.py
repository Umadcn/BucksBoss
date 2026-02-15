import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_backend():
    print("--- Starting Backend Verification ---")
    
    # 1. Login to get token
    login_data = {
        "username": "john@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", data=login_data)
    if response.status_code != 200:
        print("Login failed. Make sure the server is running and seeded.")
        return
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("Logged in successfully.")

    # 2. Add Salary Record
    salary_data = {"amount": 5000.0, "company": "Antigravity Inc."}
    response = requests.post(f"{BASE_URL}/finance/salary", params=salary_data, headers=headers)
    print(f"Update Salary Status: {response.status_code}, Response: {response.json()}")

    # 3. Add a Transaction (Goal)
    transaction_data = {
        "user_id": "dummy", # Backend overrides this
        "amount": 1500.0,
        "category": "Groceries",
        "type": "expense",
        "date": datetime.utcnow().isoformat(),
        "description": "Savings for Goal",
        "category_purpose": "Goal",
        "notes": "Testing goal tracking"
    }
    response = requests.post(f"{BASE_URL}/finance/transactions", json=transaction_data, headers=headers)
    print(f"Add Transaction Status: {response.status_code}, Response: {response.json()}")

    # 4. Check Dashboard
    response = requests.get(f"{BASE_URL}/finance/dashboard", headers=headers)
    if response.status_code == 200:
        data = response.json()
        print(f"Goal Total in Dashboard: {data.get('goal_total')}")
        print(f"Investment Total in Dashboard: {data.get('investment_total')}")
    else:
        print(f"Failed to fetch dashboard: {response.status_code}")

if __name__ == "__main__":
    test_backend()
