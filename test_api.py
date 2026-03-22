"""
Simple test script to verify Sentinel Learn API endpoints
Run this to ensure everything is working correctly
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_endpoint(method, endpoint, description, data=None):
    """Test a single endpoint and print results"""
    print(f"\n{'='*60}")
    print(f"Testing: {description}")
    print(f"Endpoint: {method} {endpoint}")
    print('='*60)
    
    try:
        if method == "GET":
            response = requests.get(f"{BASE_URL}{endpoint}")
        elif method == "POST":
            response = requests.post(f"{BASE_URL}{endpoint}", json=data)
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2)}")
            return True
        else:
            print(f"Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"Exception: {str(e)}")
        return False

def main():
    print("\n" + "="*60)
    print("SENTINEL LEARN - API TEST SUITE")
    print("="*60)
    
    tests_passed = 0
    tests_total = 0
    
    # Test 1: Get main page
    tests_total += 1
    if test_endpoint("GET", "/", "Main Page HTML"):
        tests_passed += 1
    
    # Test 2: Get first scenario
    tests_total += 1
    if test_endpoint("GET", "/api/scenario", "Get Current Scenario"):
        tests_passed += 1
    
    # Test 3: Submit answer (normal traffic scenario)
    tests_total += 1
    if test_endpoint("POST", "/api/answer", 
                    "Submit Answer (NORMAL)", 
                    {"choice": "normal"}):
        tests_passed += 1
    
    # Test 4: Get updated scenario
    tests_total += 1
    if test_endpoint("GET", "/api/scenario", "Get Next Scenario"):
        tests_passed += 1
    
    # Test 5: Submit wrong answer to test scoring
    tests_total += 1
    if test_endpoint("POST", "/api/answer", 
                    "Submit Answer (ATTACK - probably wrong)", 
                    {"choice": "attack"}):
        tests_passed += 1
    
    # Test 6: Get current score
    tests_total += 1
    if test_endpoint("GET", "/api/score", "Get Current Score"):
        tests_passed += 1
    
    # Note: Review endpoint only works after completing 3 scenarios
    # So we'll skip it for basic testing
    
    # Test 7: Reset game
    tests_total += 1
    if test_endpoint("POST", "/api/reset", "Reset Game Progress"):
        tests_passed += 1
    
    # Final Results
    print(f"\n{'='*60}")
    print(f"TEST RESULTS: {tests_passed}/{tests_total} tests passed")
    print('='*60)
    
    if tests_passed == tests_total:
        print("\n✅ All tests passed! System is working correctly.")
    else:
        print(f"\n⚠️  {tests_total - tests_passed} test(s) failed.")
    
    print("\nNote: AI explanations require Ollama to be running.")
    print("If AI is not available, you'll see fallback messages.")

if __name__ == "__main__":
    input("\nPress Enter to run tests...")
    main()
    input("\nTests complete. Press Enter to exit.")
