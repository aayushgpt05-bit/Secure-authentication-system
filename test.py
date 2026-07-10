import requests

BASE_URL = 'http://127.0.0.1:5000'

def test_api():
    print("--- 1. Testing Registration ---")
    reg_response = requests.post(f"{BASE_URL}/register", json={
        "username": "admin_user",
        "password": "supersecurepassword123"
    })
    print("Response:", reg_response.json())

    print("\n--- 2. Testing Login ---")
    login_response = requests.post(f"{BASE_URL}/login", json={
        "username": "admin_user",
        "password": "supersecurepassword123"
    })
    print("Response:", login_response.json())
    
    # Extract the token if login was successful
    token = login_response.json().get("token")

    print("\n--- 3. Testing Protected Dashboard (WITH Token) ---")
    headers = {"Authorization": f"Bearer {token}"}
    dash_response = requests.get(f"{BASE_URL}/dashboard", headers=headers)
    print("Response:", dash_response.json())

    print("\n--- 4. Testing Protected Dashboard (WITHOUT Token) ---")
    fail_response = requests.get(f"{BASE_URL}/dashboard")
    print("Response:", fail_response.json())

if __name__ == "__main__":
    test_api()