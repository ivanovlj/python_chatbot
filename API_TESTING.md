# API Testing Guide

Test the chatbot API using curl, Postman, or Python.

---

## Quick Reference

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/api/chat` | POST | Send message |
| `/api/clear-history` | POST | Clear conversation |
| `/api/config` | GET | Get configuration |

---

## Testing with cURL

### 1. Health Check

```bash
curl http://localhost:5000/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "domain_type": "dental_clinic"
}
```

---

### 2. Send Message

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is a cavity?", "user_id": "user_123"}'
```

**Expected Response:**
```json
{
  "message": "A cavity is a hole in your tooth caused by decay...",
  "user_id": "user_123",
  "domain_type": "dental_clinic"
}
```

---

### 3. Clear History

```bash
curl -X POST http://localhost:5000/api/clear-history \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user_123"}'
```

**Expected Response:**
```json
{
  "message": "Conversation history cleared",
  "user_id": "user_123"
}
```

---

### 4. Get Config

```bash
curl http://localhost:5000/api/config
```

**Expected Response:**
```json
{
  "domain_type": "dental_clinic",
  "environment": "development"
}
```

---

## Testing with Postman

### Setup

1. **Download Postman** from https://www.postman.com/downloads/
2. **Create new collection** called "Chatbot"
3. **Set base URL** to `http://localhost:5000` in environment variables

### Test Requests

#### Request 1: Health Check
- **Method:** GET
- **URL:** `{{base_url}}/health`
- **Headers:** None needed
- **Click Send** → Should return 200 status

#### Request 2: Send Message
- **Method:** POST
- **URL:** `{{base_url}}/api/chat`
- **Headers:**
  ```
  Content-Type: application/json
  ```
- **Body (raw JSON):**
  ```json
  {
    "message": "I have a toothache",
    "user_id": "user_123"
  }
  ```
- **Click Send** → Should return 200 status with chatbot response

#### Request 3: Clear History
- **Method:** POST
- **URL:** `{{base_url}}/api/clear-history`
- **Headers:**
  ```
  Content-Type: application/json
  ```
- **Body (raw JSON):**
  ```json
  {
    "user_id": "user_123"
  }
  ```

---

## Testing with Python

### Setup

```python
import requests
import json

BASE_URL = 'http://localhost:5000'

class ChatbotTester:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.user_id = 'test_user'
    
    def health_check(self):
        """Test health endpoint"""
        response = requests.get(f'{self.base_url}/health')
        print("Health Check:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}\n")
    
    def send_message(self, message):
        """Send a chat message"""
        payload = {
            'message': message,
            'user_id': self.user_id
        }
        response = requests.post(
            f'{self.base_url}/api/chat',
            json=payload,
            headers={'Content-Type': 'application/json'}
        )
        print(f"Message: {message}")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}\n")
        return response.json()
    
    def get_config(self):
        """Get configuration"""
        response = requests.get(f'{self.base_url}/api/config')
        print("Configuration:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}\n")
    
    def clear_history(self):
        """Clear conversation history"""
        payload = {'user_id': self.user_id}
        response = requests.post(
            f'{self.base_url}/api/clear-history',
            json=payload
        )
        print("Clear History:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}\n")

# Run tests
if __name__ == '__main__':
    tester = ChatbotTester()
    
    # Test 1: Health check
    tester.health_check()
    
    # Test 2: Get config
    tester.get_config()
    
    # Test 3: Send messages
    tester.send_message("What is a filling?")
    tester.send_message("How much does it cost?")
    
    # Test 4: Clear history
    tester.clear_history()
```

**Run it:**
```bash
python test_chatbot.py
```

---

## Automated Testing

### Unit Tests

Create `backend/test_app.py`:

```python
import unittest
from app import app, conversation_history

class ChatbotTestCase(unittest.TestCase):
    
    def setUp(self):
        """Set up test client"""
        self.client = app.test_client()
        self.app = app
    
    def tearDown(self):
        """Clean up after tests"""
        conversation_history.clear()
    
    def test_health_check(self):
        """Test health endpoint"""
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'healthy')
    
    def test_config(self):
        """Test config endpoint"""
        response = self.client.get('/api/config')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('domain_type', data)
    
    def test_chat_empty_message(self):
        """Test chat with empty message"""
        response = self.client.post('/api/chat', json={
            'message': '',
            'user_id': 'test_user'
        })
        self.assertEqual(response.status_code, 400)
    
    def test_chat_missing_message(self):
        """Test chat without message"""
        response = self.client.post('/api/chat', json={
            'user_id': 'test_user'
        })
        self.assertEqual(response.status_code, 400)
    
    def test_chat_valid_message(self):
        """Test valid chat message"""
        response = self.client.post('/api/chat', json={
            'message': 'Hello',
            'user_id': 'test_user'
        })
        # May fail if API key invalid, but endpoint should work
        self.assertIn(response.status_code, [200, 401])
    
    def test_clear_history(self):
        """Test clearing history"""
        # Add a message first
        self.client.post('/api/chat', json={
            'message': 'Hello',
            'user_id': 'test_user'
        })
        
        # Clear history
        response = self.client.post('/api/clear-history', json={
            'user_id': 'test_user'
        })
        self.assertEqual(response.status_code, 200)
    
    def test_invalid_endpoint(self):
        """Test invalid endpoint"""
        response = self.client.get('/invalid')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
```

**Run tests:**
```bash
cd backend
python -m pytest test_app.py -v
# or
python -m unittest test_app.py
```

---

## Load Testing

Test how many requests the server can handle:

```python
import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_URL = 'http://localhost:5000'
REQUESTS = 50
THREADS = 5

def send_request(request_num):
    """Send a single request"""
    try:
        start = time.time()
        response = requests.get(f'{BASE_URL}/health', timeout=10)
        duration = time.time() - start
        return {
            'number': request_num,
            'status': response.status_code,
            'duration': duration,
            'success': response.status_code == 200
        }
    except Exception as e:
        return {
            'number': request_num,
            'error': str(e),
            'success': False
        }

def load_test():
    """Run load test"""
    print(f"Running load test: {REQUESTS} requests with {THREADS} threads\n")
    
    results = []
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        futures = [
            executor.submit(send_request, i)
            for i in range(REQUESTS)
        ]
        
        for future in as_completed(futures):
            results.append(future.result())
    
    total_time = time.time() - start_time
    
    # Calculate stats
    successful = sum(1 for r in results if r.get('success'))
    failed = len(results) - successful
    durations = [r['duration'] for r in results if 'duration' in r]
    
    if durations:
        avg_duration = sum(durations) / len(durations)
        min_duration = min(durations)
        max_duration = max(durations)
    else:
        avg_duration = min_duration = max_duration = 0
    
    # Print results
    print("=" * 50)
    print("Load Test Results")
    print("=" * 50)
    print(f"Total Requests: {REQUESTS}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Success Rate: {(successful/REQUESTS)*100:.1f}%")
    print(f"Total Time: {total_time:.2f}s")
    print(f"Requests/sec: {REQUESTS/total_time:.2f}")
    print(f"Avg Response: {avg_duration*1000:.1f}ms")
    print(f"Min Response: {min_duration*1000:.1f}ms")
    print(f"Max Response: {max_duration*1000:.1f}ms")
    print("=" * 50)

if __name__ == '__main__':
    load_test()
```

**Run load test:**
```bash
python load_test.py
```

---

## Stress Testing

Test API with increasing load:

```bash
# Install Apache Bench
# Windows: https://httpd.apache.org/download.cgi
# macOS: brew install httpd
# Linux: sudo apt-get install apache2-utils

# Test 100 requests, 10 concurrent
ab -n 100 -c 10 http://localhost:5000/health

# Test 1000 requests, 50 concurrent
ab -n 1000 -c 50 http://localhost:5000/health
```

---

## Integration Testing

Test frontend + backend together:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_chat_flow():
    """Test full chat flow"""
    driver = webdriver.Chrome()
    
    try:
        # Open frontend
        driver.get('file:///path/to/frontend/index.html')
        
        # Wait for page load
        wait = WebDriverWait(driver, 10)
        message_input = wait.until(
            EC.presence_of_element_located((By.ID, 'messageInput'))
        )
        
        # Send message
        message_input.send_keys('Hello')
        send_button = driver.find_element(By.CLASS_NAME, 'send-button')
        send_button.click()
        
        # Wait for response
        wait.until(lambda d: len(d.find_elements(By.CLASS_NAME, 'message')) > 1)
        
        # Verify message appears
        messages = driver.find_elements(By.CLASS_NAME, 'message-content')
        assert len(messages) >= 2, "Response not found"
        
        print("✓ Chat flow test passed")
    
    finally:
        driver.quit()

if __name__ == '__main__':
    test_chat_flow()
```

---

## Common Test Scenarios

| Scenario | Test Message |
|----------|--------------|
| Greeting | "Hello" |
| Dental Question | "What is a root canal?" |
| Appointment | "Can I book an appointment?" |
| Emergency | "I have severe pain" |
| Product Info | "Do you have white teeth whitening?" |
| Order Status | "Where is my order?" |
| Returns | "How do I return items?" |

---

## Response Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | OK | Message sent successfully |
| 400 | Bad Request | Missing message field |
| 401 | Unauthorized | Invalid API key |
| 404 | Not Found | Wrong endpoint |
| 429 | Too Many Requests | Rate limited |
| 500 | Server Error | Backend crash |

---

## Testing Checklist

- [ ] Health endpoint responds
- [ ] Chat endpoint accepts messages
- [ ] API validates input (empty message rejected)
- [ ] Response includes message field
- [ ] Clear history works
- [ ] Config endpoint returns domain_type
- [ ] CORS headers present
- [ ] Error messages helpful
- [ ] Conversation history maintained
- [ ] Multiple users supported

---

## Debugging Tips

### Enable Verbose Logging

In `backend/app.py`:

```python
import logging

# Set up logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# In chat endpoint
logger.debug(f"Received message: {user_message}")
logger.debug(f"API response: {response.choices[0].message.content}")
```

### Test with curl verbose mode

```bash
curl -v http://localhost:5000/health
```

Shows all headers and response details.

### Check request/response

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "test"}' \
  -w "\nStatus: %{http_code}\n"
```

Shows HTTP status code.

---

**Happy testing! 🧪**
