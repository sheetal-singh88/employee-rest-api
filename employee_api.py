"""
Employee REST API - Python Flask Implementation
Supports JSON and XML request/response formats
"""

from flask import Flask, request, jsonify, Response
import xml.etree.ElementTree as ET
from xml.dom import minidom
import json

app = Flask(__name__)

# In-memory storage for employees
employees = []


class Employee:
    """Employee model class"""
    
    def __init__(self, emp_code, emp_name, emp_location):
        self.EmpCode = emp_code
        self.EmpName = emp_name
        self.EmpLocation = emp_location
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'EmpCode': self.EmpCode,
            'EmpName': self.EmpName,
            'EmpLocation': self.EmpLocation
        }
    
    def to_xml(self):
        """Convert to XML string"""
        root = ET.Element('Employee')
        ET.SubElement(root, 'EmpCode').text = str(self.EmpCode)
        ET.SubElement(root, 'EmpName').text = str(self.EmpName)
        ET.SubElement(root, 'EmpLocation').text = str(self.EmpLocation)
        
        # Pretty print XML
        xml_str = ET.tostring(root, encoding='unicode')
        dom = minidom.parseString(xml_str)
        return dom.toprettyxml(indent="  ")
    
    @staticmethod
    def validate(data):
        """Validate employee data"""
        errors = []
        
        if not data.get('EmpCode') or str(data.get('EmpCode')).strip() == '':
            errors.append('EmpCode is required')
        
        if not data.get('EmpName') or str(data.get('EmpName')).strip() == '':
            errors.append('EmpName is required')
        
        if not data.get('EmpLocation') or str(data.get('EmpLocation')).strip() == '':
            errors.append('EmpLocation is required')
        
        return {
            'is_valid': len(errors) == 0,
            'errors': errors
        }


def parse_request_data():
    """Parse request data from JSON or XML"""
    content_type = request.content_type
    
    if content_type and 'application/xml' in content_type:
        # Parse XML
        try:
            xml_data = request.data.decode('utf-8')
            root = ET.fromstring(xml_data)
            
            data = {}
            for child in root:
                data[child.tag] = child.text
            
            return data
        except Exception as e:
            raise ValueError(f'Invalid XML format: {str(e)}')
    else:
        # Parse JSON (default)
        return request.get_json()


def format_response(data, status_code=200):
    """Format response as JSON or XML based on Accept header"""
    accept_header = request.headers.get('Accept', '')
    
    if 'application/xml' in accept_header:
        # Return XML
        if isinstance(data, list):
            # Multiple employees
            root = ET.Element('Employees')
            for emp_data in data:
                emp_elem = ET.SubElement(root, 'Employee')
                ET.SubElement(emp_elem, 'EmpCode').text = str(emp_data['EmpCode'])
                ET.SubElement(emp_elem, 'EmpName').text = str(emp_data['EmpName'])
                ET.SubElement(emp_elem, 'EmpLocation').text = str(emp_data['EmpLocation'])
            
            xml_str = ET.tostring(root, encoding='unicode')
            dom = minidom.parseString(xml_str)
            return Response(dom.toprettyxml(indent="  "), 
                          mimetype='application/xml',
                          status=status_code)
        else:
            # Single employee
            emp = Employee(data['EmpCode'], data['EmpName'], data['EmpLocation'])
            return Response(emp.to_xml(), 
                          mimetype='application/xml',
                          status=status_code)
    else:
        # Return JSON (default)
        return jsonify(data), status_code


@app.route('/')
def index():
    """API information endpoint"""
    return jsonify({
        'message': 'Employee REST API - Python Flask',
        'version': '1.0.0',
        'endpoints': {
            'GET /api/employees': 'Get all employees',
            'GET /api/employees/<empCode>': 'Get employee by code',
            'POST /api/employees': 'Create new employee',
            'PUT /api/employees/<empCode>': 'Update employee by code',
            'DELETE /api/employees/<empCode>': 'Delete employee by code'
        },
        'supported_formats': ['application/json', 'application/xml']
    })


@app.route('/api/employees', methods=['GET'])
def get_all_employees():
    """Get all employees"""
    try:
        return format_response(employees)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees/<emp_code>', methods=['GET'])
def get_employee(emp_code):
    """Get employee by code"""
    try:
        employee = next((emp for emp in employees if emp['EmpCode'] == emp_code), None)
        
        if not employee:
            return jsonify({
                'error': 'Employee not found',
                'empCode': emp_code
            }), 404
        
        return format_response(employee)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees', methods=['POST'])
def create_employee():
    """Create new employee"""
    try:
        data = parse_request_data()
        
        # Validate employee data
        validation = Employee.validate(data)
        if not validation['is_valid']:
            return jsonify({
                'error': 'Validation failed',
                'details': validation['errors']
            }), 400
        
        # Check if employee already exists
        existing = next((emp for emp in employees if emp['EmpCode'] == data['EmpCode']), None)
        if existing:
            return jsonify({
                'error': 'Employee already exists',
                'empCode': data['EmpCode']
            }), 409
        
        # Create new employee
        new_employee = {
            'EmpCode': data['EmpCode'],
            'EmpName': data['EmpName'],
            'EmpLocation': data['EmpLocation']
        }
        employees.append(new_employee)
        
        return format_response(new_employee, 201)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees/<emp_code>', methods=['PUT'])
def update_employee(emp_code):
    """Update employee by code"""
    try:
        data = parse_request_data()
        
        # Validate employee data
        validation = Employee.validate(data)
        if not validation['is_valid']:
            return jsonify({
                'error': 'Validation failed',
                'details': validation['errors']
            }), 400
        
        # Find employee
        employee = next((emp for emp in employees if emp['EmpCode'] == emp_code), None)
        
        if not employee:
            return jsonify({
                'error': 'Employee not found',
                'empCode': emp_code
            }), 404
        
        # Update employee
        employee['EmpCode'] = data['EmpCode']
        employee['EmpName'] = data['EmpName']
        employee['EmpLocation'] = data['EmpLocation']
        
        return format_response(employee)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees/<emp_code>', methods=['DELETE'])
def delete_employee(emp_code):
    """Delete employee by code"""
    try:
        global employees
        employee = next((emp for emp in employees if emp['EmpCode'] == emp_code), None)
        
        if not employee:
            return jsonify({
                'error': 'Employee not found',
                'empCode': emp_code
            }), 404
        
        employees = [emp for emp in employees if emp['EmpCode'] != emp_code]
        
        return jsonify({
            'message': 'Employee deleted successfully',
            'employee': employee
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 50)
    print("Employee REST API Server Starting...")
    print("=" * 50)
    print("Server running at: http://localhost:5000")
    print("API Documentation: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)

# Made with Bob
