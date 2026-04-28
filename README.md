# Employee REST API - Python Flask Version

A complete REST API for managing employee data with support for both JSON and XML formats, built with Python Flask.

## Features

- ✅ **POST** - Create new employee
- ✅ **PUT** - Update existing employee
- ✅ **GET** - Retrieve employee(s)
- ✅ **DELETE** - Delete employee
- ✅ Support for both JSON and XML request/response formats
- ✅ Input validation
- ✅ Error handling
- ✅ No external database required (uses in-memory storage)

## Employee Data Model

```json
{
  "EmpCode": "string",
  "EmpName": "string",
  "EmpLocation": "string"
}
```

## Quick Start

### Method 1: One-Click Installation (Easiest)

1. Double-click `install_and_run.bat`
2. The script will:
   - Check Python installation
   - Install Flask
   - Start the server automatically

### Method 2: Manual Installation

1. Install Flask:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
python employee_api.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### 1. Get All Employees
**GET** `/api/employees`

**Example:**
```bash
curl http://localhost:5000/api/employees
```

**Response (JSON):**
```json
[
  {
    "EmpCode": "E001",
    "EmpName": "John Doe",
    "EmpLocation": "New York"
  }
]
```

**Response (XML):**
```bash
curl http://localhost:5000/api/employees -H "Accept: application/xml"
```

### 2. Get Employee by Code
**GET** `/api/employees/:empCode`

**Example:**
```bash
curl http://localhost:5000/api/employees/E001
```

### 3. Create New Employee
**POST** `/api/employees`

**JSON Example:**
```bash
curl -X POST http://localhost:5000/api/employees ^
  -H "Content-Type: application/json" ^
  -d "{\"EmpCode\":\"E001\",\"EmpName\":\"John Doe\",\"EmpLocation\":\"New York\"}"
```

**XML Example:**
```bash
curl -X POST http://localhost:5000/api/employees ^
  -H "Content-Type: application/xml" ^
  -d "<?xml version=\"1.0\"?><Employee><EmpCode>E002</EmpCode><EmpName>Jane Smith</EmpName><EmpLocation>Boston</EmpLocation></Employee>"
```

### 4. Update Employee
**PUT** `/api/employees/:empCode`

**JSON Example:**
```bash
curl -X PUT http://localhost:5000/api/employees/E001 ^
  -H "Content-Type: application/json" ^
  -d "{\"EmpCode\":\"E001\",\"EmpName\":\"John Smith\",\"EmpLocation\":\"Los Angeles\"}"
```

**XML Example:**
```bash
curl -X PUT http://localhost:5000/api/employees/E001 ^
  -H "Content-Type: application/xml" ^
  -d "<?xml version=\"1.0\"?><Employee><EmpCode>E001</EmpCode><EmpName>John Smith</EmpName><EmpLocation>Los Angeles</EmpLocation></Employee>"
```

### 5. Delete Employee
**DELETE** `/api/employees/:empCode`

**Example:**
```bash
curl -X DELETE http://localhost:5000/api/employees/E001
```

## Testing with Python

Create a test file `test_api.py`:

```python
import requests
import json

BASE_URL = "http://localhost:5000/api/employees"

# Create employee (JSON)
employee_data = {
    "EmpCode": "E001",
    "EmpName": "John Doe",
    "EmpLocation": "New York"
}

response = requests.post(BASE_URL, json=employee_data)
print("Create:", response.json())

# Get all employees
response = requests.get(BASE_URL)
print("All Employees:", response.json())

# Get specific employee
response = requests.get(f"{BASE_URL}/E001")
print("Get Employee:", response.json())

# Update employee
update_data = {
    "EmpCode": "E001",
    "EmpName": "John Smith",
    "EmpLocation": "Los Angeles"
}
response = requests.put(f"{BASE_URL}/E001", json=update_data)
print("Update:", response.json())

# Delete employee
response = requests.delete(f"{BASE_URL}/E001")
print("Delete:", response.json())
```

Run the test:
```bash
pip install requests
python test_api.py
```

## Testing with PowerShell

### Create Employee (JSON)
```powershell
$body = @{
    EmpCode = "E001"
    EmpName = "John Doe"
    EmpLocation = "New York"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/api/employees" -Method Post -Body $body -ContentType "application/json"
```

### Get All Employees
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/employees" -Method Get
```

### Update Employee
```powershell
$body = @{
    EmpCode = "E001"
    EmpName = "John Smith"
    EmpLocation = "Los Angeles"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/api/employees/E001" -Method Put -Body $body -ContentType "application/json"
```

### Delete Employee
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/employees/E001" -Method Delete
```

## Testing with Postman

1. **Set Request Type:** POST, PUT, GET, or DELETE
2. **Set URL:** `http://localhost:5000/api/employees` or `http://localhost:5000/api/employees/:empCode`
3. **For JSON:**
   - Headers: `Content-Type: application/json`
   - Body → raw → JSON
4. **For XML:**
   - Headers: `Content-Type: application/xml`
   - Body → raw → XML
5. **To receive XML response:**
   - Headers: `Accept: application/xml`

## Error Responses

### 400 Bad Request
```json
{
  "error": "Validation failed",
  "details": ["EmpCode is required", "EmpName is required"]
}
```

### 404 Not Found
```json
{
  "error": "Employee not found",
  "empCode": "E999"
}
```

### 409 Conflict
```json
{
  "error": "Employee already exists",
  "empCode": "E001"
}
```

## Project Structure

```
employee-api-python/
├── employee_api.py          # Main API server
├── requirements.txt         # Python dependencies
├── install_and_run.bat      # Auto-install and run script
├── test_requests.py         # Python test script
└── README.md               # This file
```

## Requirements

- Python 3.7 or higher
- Flask 3.0.0

## Notes

- This implementation uses in-memory storage. Data will be lost when the server stops.
- For production, integrate with a database (SQLite, PostgreSQL, MongoDB, etc.)
- All fields (EmpCode, EmpName, EmpLocation) are required
- EmpCode must be unique
- The API supports content negotiation based on `Content-Type` and `Accept` headers
- Server runs on port 5000 by default

## Advantages of Python Version

✅ **No Node.js required** - Uses Python which you already have
✅ **Simple installation** - Just `pip install flask`
✅ **Easy to understand** - Clean Python code
✅ **Built-in XML support** - No additional libraries needed
✅ **Fast development** - Flask is lightweight and simple

## Troubleshooting

### Issue: "Flask not found"
**Solution:** Install Flask using:
```bash
pip install flask
```

### Issue: Port 5000 already in use
**Solution:** Change the port in `employee_api.py` (last line):
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

### Issue: Python not found
**Solution:** Ensure Python is installed and added to PATH

## License

ISC