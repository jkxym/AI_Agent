import sqlite3
import requests
from config import DEEPSEEK_API_KEY, LEARNING_DB_PATH

# Test 1: Check database initialization
def test_database():
    print("Testing database initialization...")
    try:
        conn = sqlite3.connect(LEARNING_DB_PATH)
        cursor = conn.cursor()
        
        # Check if knowledge table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='knowledge';")
        result = cursor.fetchone()
        
        if result:
            print("✅ Database initialized successfully")
            print("✅ Knowledge table exists")
        else:
            print("❌ Knowledge table does not exist")
        
        conn.close()
    except Exception as e:
        print(f"❌ Database error: {str(e)}")

# Test 2: Check DeepSeek API
def test_deepseek_api():
    print("\nTesting DeepSeek API...")
    try:
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "user", "content": "Hello!"}
            ],
            "max_tokens": 100
        }
        
        response = requests.post(url, headers=headers, json=data)
        print(f"API Response Status: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ DeepSeek API is working")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ API error: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {str(e)}")

if __name__ == "__main__":
    test_database()
    test_deepseek_api()
