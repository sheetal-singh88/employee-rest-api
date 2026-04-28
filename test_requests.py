"""
Test script for Employee REST API
Run this after starting the server to test all endpoints
"""

import requests
import json

BASE_URL = "http://localhost:5000/api/employees"

def print_response(title, response):
    """Print formatted response"""
    print("\n" + "="*60)
    print(f"TEST: {title}")
    print("="*60)
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    try:
        print(json.dumps(response.json(), indent=2))
    except:
        print(response.text)
    print("="*60)

def test_api():
    """Run all API tests"""
    
    print("\n" + "#"*60)
    print("# Employee REST API - Test Suite")
    print("#"*60)
    
    # Test 1: Get all employees (should be empty initially)
    response = requests.get(BASE_URL)
    print_response("GET All Employees (Empty)", response)
    
    # Test 2: Create employee E001 (JSON)
    employee1 = {
        "EmpCode": "E001",
        "EmpName": "John Doe",
        "EmpLocation": "New York"
    }
    response = requests.post(BASE_URL, json=employee1)
    print_response("POST Create Employee E001 (JSON)", response)
    
    # Test 3: Create employee E002 (JSON)
    employee2 = {
        "EmpCode": "E002",
        "EmpName": "Jane Smith",
        "EmpLocation": "Boston"
    }
    response = requests.post(BASE_URL, json=employee2)
    print_response("POST Create Employee E002 (JSON)", response)
    
    # Test 4: Create employee E003 (XML)
    xml_data = """<?xml version="1.0" encoding="UTF-8"?>
<Employee>
    <EmpCode>E003</EmpCode>
    <EmpName>Bob Johnson</EmpName>
    <EmpLocation>Chicago</EmpLocation>
</Employee>"""
    
    headers = {'Content-Type': 'application/xml'}
    response = requests.post(BASE_URL, data=xml_data, headers=headers)
    print_response("POST Create Employee E003 (XML)", response)
    
    # Test 5: Get all employees (should have 3 now)
    response = requests.get(BASE_URL)
    print_response("GET All Employees (3 employees)", response)
    
    # Test 6: Get specific employee
    response = requests.get(f"{BASE_URL}/E001")
    print_response("GET Employee E001", response)
    
    # Test 7: Get employee as XML
    headers = {'Accept': 'application/xml'}
    response = requests.get(f"{BASE_URL}/E002", headers=headers)
    print_response("GET Employee E002 (XML Response)", response)
    
    # Test 8: Update employee (JSON)
    update_data = {
        "EmpCode": "E001",
        "EmpName": "John Smith",
        "EmpLocation": "Los Angeles"
    }
    response = requests.put(f"{BASE_URL}/E001", json=update_data)
    print_response("PUT Update Employee E001 (JSON)", response)
    
    # Test 9: Update employee (XML)
    xml_update = """<?xml version="1.0" encoding="UTF-8"?>
<Employee>
    <EmpCode>E002</EmpCode>
    <EmpName>Jane Williams</EmpName>
    <EmpLocation>Seattle</EmpLocation>
</Employee>"""
    
    headers = {'Content-Type': 'application/xml'}
    response = requests.put(f"{BASE_URL}/E002", data=xml_update, headers=headers)
    print_response("PUT Update Employee E002 (XML)", response)
    
    # Test 10: Try to create duplicate employee (should fail)
    response = requests.post(BASE_URL, json=employee1)
    print_response("POST Create Duplicate E001 (Should Fail - 409)", response)
    
    # Test 11: Try to get non-existent employee (should fail)
    response = requests.get(f"{BASE_URL}/E999")
    print_response("GET Non-existent Employee E999 (Should Fail - 404)", response)
    
    # Test 12: Try to create employee with missing fields (should fail)
    invalid_employee = {
        "EmpCode": "E999",
        "EmpName": "Invalid User"
        # Missing EmpLocation
    }
    response = requests.post(BASE_URL, json=invalid_employee)
    print_response("POST Create Invalid Employee (Should Fail - 400)", response)
    
    # Test 13: Delete employee
    response = requests.delete(f"{BASE_URL}/E003")
    print_response("DELETE Employee E003", response)
    
    # Test 14: Try to get deleted employee (should fail)
    response = requests.get(f"{BASE_URL}/E003")
    print_response("GET Deleted Employee E003 (Should Fail - 404)", response)
    
    # Test 15: Get all employees (should have 2 now)
    response = requests.get(BASE_URL)
    print_response("GET All Employees (2 remaining)", response)
    
    # Test 16: Get all employees as XML
    headers = {'Accept': 'application/xml'}
    response = requests.get(BASE_URL, headers=headers)
    print_response("GET All Employees (XML Response)", response)
    
    print("\n" + "#"*60)
    print("# Test Suite Completed!")
    print("#"*60)
    print("\nSummary:")
    print("- Created 3 employees (2 JSON, 1 XML)")
    print("- Updated 2 employees (1 JSON, 1 XML)")
    print("- Deleted 1 employee")
    print("- Tested error cases (duplicate, not found, validation)")
    print("- Tested both JSON and XML formats")
    print("\nFinal state: 2 employees remaining (E001, E002)")
    print("#"*60 + "\n")


if __name__ == "__main__":
    try:
        # Test if server is running
        response = requests.get("http://localhost:5000/")
        print("\n✓ Server is running!")
        
        # Run tests
        test_api()
        
    except requests.exceptions.ConnectionError:
        print("\n" + "="*60)
        print("ERROR: Cannot connect to the server!")
        print("="*60)
        print("\nPlease make sure the server is running:")
        print("1. Open a terminal")
        print("2. Navigate to employee-api-python folder")
        print("3. Run: python employee_api.py")
        print("\nThen run this test script again.")
        print("="*60 + "\n")
    except Exception as e:
        print(f"\nERROR: {str(e)}\n")

# Made with Bob
