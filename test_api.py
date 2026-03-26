import requests

# Ensure your FastAPI server is running (e.g., `uvicorn app.main:app --reload`)
BASE_URL = "http://127.0.0.1:8000"

def test_generate():
    print("Testing /generate endpoint...")
    # Dummy data as a dictionary
    payload = {
        "query": "Get the top 5 users who joined last month using a window function",
        "pg_version": "18"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/generate", json=payload)
        response.raise_for_status()
        result = response.json()
        
        print("\n✅ Success!")
        print(f"Generated SQL:\n{result.get('sql')}")
        print(f"\nContext Used:\n{result.get('docs_used')}")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the server. Is FastAPI running on port 8000?")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_generate()
