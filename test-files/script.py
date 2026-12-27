import requests
import json

# API Configuration
API_KEY = "sk-proj-abc123xyz789"
API_BASE_URL = "https://api.example.com"

# Database credentials
DB_PASSWORD = "supersecret"
DB_USER = "admin"

def fetch_data():
    response = requests.get(f"{API_BASE_URL}/data", headers={"Authorization": API_KEY})
    return response.json()
