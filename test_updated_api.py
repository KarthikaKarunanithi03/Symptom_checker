import requests
import json

# Test the symptom checker API
url = "http://localhost:8000/analyze"
test_symptoms = "cold and headache"

print(f"Testing with symptoms: '{test_symptoms}'")
print("-" * 60)

try:
    response = requests.post(
        url,
        json={"symptoms": test_symptoms},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        data = response.json()
        print("✓ API Response received successfully!\n")
        print(json.dumps(data, indent=2))
    else:
        print(f"✗ Error: Status code {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"✗ Error: {e}")
