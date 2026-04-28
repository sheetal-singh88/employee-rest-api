# Deployment Guide - Employee REST API

## Understanding the Connection Error

**Error:** `Connection refused: localhost/127.0.0.1:5000`

This error occurs when:
1. The API server is not running
2. The API server is running on a different machine
3. Firewall is blocking the connection
4. The production server is trying to connect to its own localhost instead of your API server

## Solution Options

### Option 1: Run API on Production Server (Recommended)

If you have access to the production server:

1. Copy the `employee-api-python` folder to the production server
2. Install Flask on the production server:
   ```bash
   pip install flask
   ```
3. Run the API server on production:
   ```bash
   python employee_api.py
   ```
4. Update your Selenium tests to use `http://localhost:5000`

### Option 2: Make API Accessible from Network

If the API runs on your local machine and production server needs to access it:

#### Step 1: Find Your IP Address

**Windows:**
```bash
ipconfig
```
Look for "IPv4 Address" (e.g., 192.168.1.100)

**Or use PowerShell:**
```powershell
(Get-NetIPAddress -AddressFamily IPv4 | Where-Object {$_.InterfaceAlias -notlike "*Loopback*"}).IPAddress
```

#### Step 2: Update API Server Configuration

The API is already configured to listen on all interfaces (`0.0.0.0`), so it should be accessible from the network.

#### Step 3: Configure Firewall

**Windows Firewall:**
1. Open Windows Defender Firewall
2. Click "Advanced settings"
3. Click "Inbound Rules" → "New Rule"
4. Select "Port" → Next
5. Select "TCP" and enter port "5000" → Next
6. Select "Allow the connection" → Next
7. Check all profiles → Next
8. Name it "Employee API" → Finish

**Or use PowerShell (Run as Administrator):**
```powershell
New-NetFirewallRule -DisplayName "Employee API" -Direction Inbound -LocalPort 5000 -Protocol TCP -Action Allow
```

#### Step 4: Update Production Server Configuration

In your Selenium tests or production configuration, change:
- FROM: `http://localhost:5000`
- TO: `http://YOUR_IP_ADDRESS:5000`

Example: `http://192.168.1.100:5000`

### Option 3: Deploy on a Shared Server

Deploy the API on a server accessible to both your machine and production:

1. **Cloud Options:**
   - AWS EC2
   - Azure VM
   - Google Cloud
   - Heroku (free tier available)

2. **Internal Server:**
   - Company's internal server
   - Shared development server

### Option 4: Use Different Port

If port 5000 is blocked or in use:

1. Edit `employee_api.py` (last line):
   ```python
   app.run(host='0.0.0.0', port=8080, debug=True)
   ```

2. Update firewall rule for the new port

3. Update production configuration to use new port

## Testing Connectivity

### From Your Machine

Test if the API is accessible:

```bash
# Test locally
curl http://localhost:5000

# Test via IP
curl http://YOUR_IP_ADDRESS:5000
```

**PowerShell:**
```powershell
# Test locally
Invoke-RestMethod -Uri "http://localhost:5000"

# Test via IP
Invoke-RestMethod -Uri "http://YOUR_IP_ADDRESS:5000"
```

### From Production Server

If you have access to production server, test connectivity:

```bash
# Test connection
curl http://YOUR_API_SERVER_IP:5000

# Or
telnet YOUR_API_SERVER_IP 5000
```

## Configuration File for Different Environments

Create `config.py`:

```python
import os

class Config:
    # Default configuration
    HOST = '0.0.0.0'  # Listen on all interfaces
    PORT = 5000
    DEBUG = True
    
class DevelopmentConfig(Config):
    DEBUG = True
    
class ProductionConfig(Config):
    DEBUG = False
    HOST = '0.0.0.0'
    PORT = 5000

# Select configuration based on environment
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
```

## Selenium Test Configuration

Update your Selenium tests to use the correct URL:

```python
# For local testing
API_BASE_URL = "http://localhost:5000"

# For production (update with actual IP)
API_BASE_URL = "http://192.168.1.100:5000"

# Or use environment variable
import os
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:5000')
```

## Common Issues and Solutions

### Issue 1: "Connection Refused"
**Causes:**
- API server not running
- Wrong IP address
- Firewall blocking

**Solutions:**
1. Verify server is running: `curl http://localhost:5000`
2. Check firewall settings
3. Verify IP address is correct

### Issue 2: "Timeout"
**Causes:**
- Network issue
- Firewall blocking
- Server too slow

**Solutions:**
1. Check network connectivity
2. Increase timeout in Selenium
3. Check server logs

### Issue 3: "404 Not Found"
**Causes:**
- Wrong endpoint URL
- API not properly configured

**Solutions:**
1. Verify endpoint: `http://SERVER:5000/api/employees`
2. Check API logs
3. Test with curl first

### Issue 4: "Cannot access from production"
**Causes:**
- Production server on different network
- VPN required
- Security restrictions

**Solutions:**
1. Deploy API on production server
2. Use VPN if required
3. Contact network administrator

## Production Deployment Checklist

- [ ] API server is running
- [ ] Firewall configured to allow port 5000
- [ ] IP address is correct and accessible
- [ ] Selenium tests updated with correct URL
- [ ] Test connectivity from production server
- [ ] Consider using HTTPS for production
- [ ] Set DEBUG=False for production
- [ ] Implement proper authentication if needed
- [ ] Set up logging
- [ ] Configure database instead of in-memory storage

## Security Considerations for Production

1. **Use HTTPS:** Install SSL certificate
2. **Authentication:** Add API key or token authentication
3. **Rate Limiting:** Prevent abuse
4. **CORS:** Configure allowed origins
5. **Input Validation:** Already implemented
6. **Logging:** Monitor access and errors

## Need Help?

If you're still having issues:

1. **Check if server is running:**
   ```bash
   netstat -an | findstr :5000
   ```

2. **Check server logs** in the terminal where API is running

3. **Test from same machine first** before testing from production

4. **Verify network connectivity** between machines

5. **Contact your network administrator** if on corporate network