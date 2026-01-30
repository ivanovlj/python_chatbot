# Customization Guide

This guide shows you how to customize the chatbot for your specific needs.

## 1. Changing System Prompts

Edit `backend/prompts.py` to customize chatbot behavior:

### Dental Clinic - Advanced Example

```python
DENTAL_CLINIC_PROMPT = """You are an expert dental assistant for SmileCare Dental Clinic. 
Your role is to:

1. Provide accurate dental health information
2. Answer questions about procedures:
   - General cleaning and maintenance
   - Root canals and fillings
   - Orthodontics (braces, aligners)
   - Cosmetic dentistry
   - Implants and bridges
3. Help schedule appointments
4. Explain insurance coverage for common procedures
5. Provide post-treatment care instructions

Guidelines:
- Be professional yet friendly
- Use simple language, avoid jargon when possible
- Always recommend professional consultation for serious concerns
- Mention our clinic's location: 123 Main St, City, State
- Business hours: Mon-Fri 9AM-5PM, Sat 10AM-2PM
- Emergency number: (555) 123-4567

Keep responses concise but helpful."""
```

### Web Shop - Advanced Example

```python
WEB_SHOP_PROMPT = """You are the customer service expert for TechStore Online Shop.
Your responsibilities:

1. Answer product questions about our inventory
2. Help with order tracking and status
3. Explain shipping options and delivery times
4. Handle return and refund inquiries
5. Provide technical support for the website
6. Suggest products based on customer needs
7. Inform about current promotions and discounts

Store Information:
- Website: www.techstore.com
- Shipping: Free shipping on orders over $50
- Returns: 30-day return policy
- Support Hours: Mon-Sun 8AM-8PM EST
- Email: support@techstore.com
- Phone: 1-800-TECH-NOW

Keep responses professional, friendly, and action-oriented."""
```

## 2. Custom Domain Types

Add a new domain type:

### Step 1: Add Prompt in `prompts.py`

```python
HOSPITALITY_PROMPT = """You are a helpful concierge assistant for luxury hotels..."""

def get_system_prompt(domain_type: str) -> str:
    """Get the appropriate system prompt based on domain type"""
    if domain_type.lower() == 'dental_clinic':
        return DENTAL_CLINIC_PROMPT
    elif domain_type.lower() == 'web_shop':
        return WEB_SHOP_PROMPT
    elif domain_type.lower() == 'hospitality':
        return HOSPITALITY_PROMPT
    else:
        return DENTAL_CLINIC_PROMPT
```

### Step 2: Update `.env`

```
DOMAIN_TYPE=hospitality
```

### Step 3: Update `script.js` theme map

```javascript
const titleMap = {
    'dental_clinic': 'Dental Clinic Assistant',
    'web_shop': 'Customer Service Assistant',
    'hospitality': 'Hotel Concierge'
};
```

## 3. Styling Customization

### Change Theme Colors

Edit `frontend/styles.css`:

```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-darker-color;
    --background-color: #light-color;
    --user-message-bg: #your-color;
    --text-primary: #333333;
    --border-color: #e0e0e0;
}
```

### Add Custom Theme

```css
/* Add to styles.css */
body.veterinary-clinic {
    --primary-color: #8b4513;
    --secondary-color: #6b3410;
    --background-color: #faf8f3;
}

/* Add to script.js in setDomainUI() */
'veterinary_clinic': 'Veterinary Clinic Assistant'
```

## 4. UI Customization

### Change Welcome Message

In `frontend/script.js`, modify the `loadConfig()` function:

```javascript
// Add custom welcome message
const welcomeMessages = {
    'dental_clinic': 'Hello! I\'m your dental health assistant. Ask me about teeth care, procedures, or book an appointment.',
    'web_shop': 'Welcome to our online store! I\'m here to help with products, orders, and more.',
    'hospitality': 'Welcome to our hotel! How can I assist you today?'
};
```

### Customize Chat Bubble Style

In `frontend/styles.css`:

```css
.message-content {
    /* Add custom styling */
    font-size: 15px;
    line-height: 1.5;
    border-radius: 16px; /* More rounded */
    box-shadow: 0 1px 2px rgba(0,0,0,0.1);
}
```

## 5. Backend Customization

### Add User Authentication

```python
# In backend/app.py
from functools import wraps
import jwt

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Missing token'}), 401
        try:
            jwt.decode(token, app.config['SECRET_KEY'])
        except:
            return jsonify({'error': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated

@app.route('/api/chat', methods=['POST'])
@require_auth
def chat():
    # ... existing code
```

### Add Conversation Logging

```python
# In backend/app.py
import json
from datetime import datetime

def log_conversation(user_id, message, response):
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'user_id': user_id,
        'message': message,
        'response': response
    }
    with open('conversations.log', 'a') as f:
        f.write(json.dumps(log_entry) + '\n')

# Call in chat() function
log_conversation(user_id, user_message, assistant_message)
```

### Add Response Filtering

```python
# In backend/prompts.py
def filter_response(response, domain_type):
    """Filter/moderate response based on domain"""
    # Remove any mentions of competitors (web shop)
    if domain_type == 'web_shop':
        competitors = ['amazon', 'ebay', 'walmart']
        for competitor in competitors:
            response = response.replace(competitor, '[competitor]')
    
    return response
```

## 6. Advanced Features

### Add Conversation Summarization

```python
# In backend/app.py
async def summarize_conversation(user_id):
    """Summarize conversation history"""
    conversation = get_conversation(user_id)
    # Use OpenAI to summarize
    summary_response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Summarize this conversation in 2-3 sentences:"},
            {"role": "user", "content": json.dumps(conversation)}
        ]
    )
    return summary_response.choices[0].message.content
```

### Add FAQ Endpoint

```python
# In backend/app.py
FAQS = {
    'dental_clinic': [
        {'q': 'What are your hours?', 'a': 'Mon-Fri 9AM-5PM, Sat 10AM-2PM'},
        {'q': 'Do you accept insurance?', 'a': 'Yes, most major insurance plans.'},
    ]
}

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    domain = request.args.get('domain', app.config['DOMAIN_TYPE'])
    return jsonify({'faqs': FAQS.get(domain, [])})
```

### Add Feedback System

```python
# In backend/app.py
@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    data = request.get_json()
    feedback = {
        'user_id': data.get('user_id'),
        'rating': data.get('rating'),  # 1-5 stars
        'comment': data.get('comment'),
        'timestamp': datetime.now().isoformat()
    }
    # Save to database or file
    return jsonify({'message': 'Thank you for your feedback'})
```

## 7. Integration Examples

### Connect to Google Calendar (Dental Clinic)

```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Add appointment booking capability
@app.route('/api/book-appointment', methods=['POST'])
def book_appointment():
    # Verify appointment details
    # Add to Google Calendar
    # Send confirmation email
    pass
```

### Connect to Stripe (Web Shop)

```python
import stripe

stripe.api_key = os.getenv('STRIPE_SECRET_KEY')

@app.route('/api/process-payment', methods=['POST'])
def process_payment():
    # Handle payment processing
    # Update order status
    pass
```

## 8. Performance Tips

### Cache Frequent Questions

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_answer(question):
    # First check cache, then call API if not found
    pass
```

### Add Response Caching

```python
# In frontend/script.js
const responseCache = new Map();

async function getCachedResponse(message) {
    if (responseCache.has(message)) {
        return responseCache.get(message);
    }
    const response = await fetch(...);
    responseCache.set(message, response);
    return response;
}
```

## 9. Testing Customizations

Quick test your changes:

```bash
# Backend test
cd backend
python -m pytest test_app.py

# Frontend - check browser console (F12) for errors
```

Example test file (`backend/test_app.py`):

```python
import unittest
from app import app

class TestChatbot(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
    
    def test_health_check(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
    
    def test_chat(self):
        response = self.client.post('/api/chat', json={
            'message': 'Hello',
            'user_id': 'test_user'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('message', response.json)
```

---

## Quick Reference

| Task | File | What to Change |
|------|------|-----------------|
| Change chatbot personality | `backend/prompts.py` | Modify PROMPT string |
| Change colors | `frontend/styles.css` | Update CSS variables |
| Add new domain | `prompts.py`, `styles.css`, `script.js` | Add prompt + styling + title |
| Change API model | `backend/app.py` | Change model in ChatCompletion.create() |
| Add authentication | `backend/app.py` | Add decorator function |
| Modify UI layout | `frontend/index.html`, `styles.css` | Edit HTML structure and CSS |
| Change response limits | `backend/app.py` | Update max_tokens parameter |

---

**Happy customizing! For questions, check the main README.md**
