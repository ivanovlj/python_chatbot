# AI Chatbot - Dental Clinic & Web Shop Assistant

A modern, full-stack chatbot application with Flask backend and vanilla JavaScript frontend. Features OpenAI GPT-3.5 integration with intelligent fallback responses for when the API is unavailable. Perfect portfolio piece demonstrating full-stack development capabilities.

![Python](https://img.shields.io/badge/Python-3.14-blue) ![Flask](https://img.shields.io/badge/Flask-3.0.0-green) ![OpenAI](https://img.shields.io/badge/OpenAI-0.28.0-orange)

## 🌟 Features

✅ **Dual Domain Support**
- Dental Clinic Assistant - Handles appointments, services, pricing, and dental care questions
- Web Shop Customer Service - Manages products, orders, shipping, and returns

✅ **Smart Fallback System**
- Pattern-matching responses when OpenAI API is unavailable
- No API key required for basic functionality
- Seamless transition between AI and rule-based responses

✅ **Modern Dark UI**
- Beautiful dark theme with green accents
- Smooth animations and transitions
- Loading indicators with bounce effects
- Tailwind-inspired gradient buttons
- Fully responsive design

✅ **Backend Features**
- Flask REST API with CORS support
- OpenAI GPT-3.5-turbo integration
- In-memory conversation history
- Comprehensive error handling
- Environment-based configuration

✅ **Security**
- API keys stored in environment variables (not in code)
- XSS protection in frontend
- CORS configuration for secure access
- Input validation and sanitization

## 📁 Project Structure

```
python-chatbot/
├── backend/
│   ├── app.py              # Main Flask application with fallback logic
│   ├── config.py           # Environment-based configuration
│   ├── prompts.py          # Domain-specific AI prompts
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example        # Template for environment variables
│   └── .env                # Your credentials (DO NOT COMMIT)
├── frontend/
│   ├── index.html          # Chat interface
│   ├── styles.css          # Modern dark theme styling
│   └── script.js           # Frontend logic and API calls
├── .gitignore             # Protects sensitive files
└── README.md              # Documentation
```

## 🚀 Prerequisites

- Python 3.14 or higher
- OpenAI API key (optional - works without it using fallback responses)
- Modern web browser
- Modern web browser
- pip (Python package manager)

## Installation

### 1. Clone or Navigate to Project

```bash
cd path/to/python-chatbot
```

### 2. Set Up Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env file and add your OpenAI API key
# OPENAI_API_KEY=sk-your-api-key-here
# DOMAIN_TYPE=dental_clinic  # or 'web_shop'
```

## Running the Application

### Start Backend Server

```bash
# Make sure you're in the backend directory and virtual environment is activated
python app.py
```

You should see:
```
* Running on http://0.0.0.0:5000
```

### Open Frontend

1. Navigate to the `frontend` folder
2. Open `index.html` in your web browser, or
3. Serve it with a simple HTTP server:

```bash
# Using Python (from frontend directory)
# Python 3.x
python -m http.server 8000

# Then open: http://localhost:8000
```

## Configuration

### Domain Types

#### Dental Clinic
- Focus: Patient inquiries, dental procedures, appointments, hygiene tips
- Prompt: Professional medical guidance with empathy
- UI Theme: Blue gradient

**Set in `.env`:**
```
DOMAIN_TYPE=dental_clinic
```

#### Web Shop
- Focus: Product information, orders, shipping, returns, customer service
- Prompt: Friendly customer support
- UI Theme: Red/coral gradient

**Set in `.env`:**
```
DOMAIN_TYPE=web_shop
```

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `OPENAI_API_KEY` | ✅ Yes | - | Your OpenAI API key |
| `DOMAIN_TYPE` | No | `dental_clinic` | `dental_clinic` or `web_shop` |
| `FLASK_ENV` | No | `development` | `development` or `production` |
| `FLASK_DEBUG` | No | `True` | Enable debug mode |

## API Endpoints

### 1. Health Check
```
GET /health
```
Response:
```json
{
  "status": "healthy",
  "domain_type": "dental_clinic"
}
```

### 2. Chat Message
```
POST /api/chat
Content-Type: application/json

{
  "message": "What are the symptoms of cavities?",
  "user_id": "user_123"  // optional, defaults to 'default_user'
}
```
Response:
```json
{
  "message": "Cavity symptoms include...",
  "user_id": "user_123",
  "domain_type": "dental_clinic"
}
```

### 3. Clear History
```
POST /api/clear-history
Content-Type: application/json

{
  "user_id": "user_123"
}
```
Response:
```json
{
  "message": "Conversation history cleared",
  "user_id": "user_123"
}
```

### 4. Get Configuration
```
GET /api/config
```
Response:
```json
{
  "domain_type": "dental_clinic",
  "environment": "development"
}
```

## Customization

### Modify System Prompts

Edit `backend/prompts.py` to customize chatbot behavior:

```python
DENTAL_CLINIC_PROMPT = """Your custom prompt here..."""
WEB_SHOP_PROMPT = """Your custom prompt here..."""
```

### Customize Styling

Edit `frontend/styles.css` to change:
- Colors (CSS variables at the top)
- Fonts
- Layout
- Responsive breakpoints

### Add Features

#### Database Integration
Replace the in-memory conversation history with a database:
```python
# In backend/app.py
# Replace: conversation_history = {}
# With: SQLAlchemy models or MongoDB
```

#### Authentication
Add user authentication:
```python
# Add Flask-JWT or similar
```

#### File Upload
Support file uploads for documents/images:
```python
# Add file handling routes
```

## Troubleshooting

### "Module not found" errors
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

### CORS errors in browser console
- Make sure backend is running on `http://localhost:5000`
- Check that CORS is properly configured in `app.py`

### "Authentication failed" error
- Verify your OpenAI API key is correct
- Check `.env` file has the key set
- Ensure key has API access permissions

### Backend not responding
```bash
# Check if port 5000 is already in use
# Try running on a different port by editing app.py:
# app.run(port=5001)
```

### Slow responses
- This is normal for the first few requests (API startup)
- Check your internet connection
- Verify OpenAI API status at https://status.openai.com

## Performance Tips

1. **Increase max_tokens** in `app.py` for longer responses (uses more API credits)
2. **Cache responses** for common questions
3. **Use gpt-4** for better responses (requires access and higher cost)
4. **Implement database** for persistent storage instead of in-memory history

## Security Considerations

### Before Production Deployment:

1. **API Keys**: Never commit `.env` files with real keys
2. **CORS**: Configure to allow only your domain:
   ```python
   CORS(app, resources={
       r"/api/*": {"origins": "https://yourdomain.com"}
   })
   ```
3. **Rate Limiting**: Add rate limiting to prevent abuse
4. **Authentication**: Implement user authentication
5. **Input Validation**: Add stricter input validation
6. **Database**: Move from in-memory to persistent database

## Cost Management

OpenAI API usage is charged per token. To manage costs:

1. **Monitor usage** in your OpenAI dashboard
2. **Set spending limits** in account settings
3. **Use gpt-3.5-turbo** for cost-effective responses
4. **Implement conversation length limits**
5. **Cache frequently asked questions**

Example to limit tokens:
```python
# In app.py - reduce max_tokens
response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=messages,
    max_tokens=300,  # Reduced from 500
    temperature=0.7
)
```

## Support

For issues:
1. Check OpenAI documentation: https://platform.openai.com/docs
2. Review error messages in browser console and backend logs
3. Verify all environment variables are set correctly
4. Check that both frontend and backend are running

## License

This project is free to use and modify.

## Future Enhancements

- [ ] Multi-language support
- [ ] Vector databases for context injection
- [ ] Advanced analytics dashboard
- [ ] Custom knowledge base integration
- [ ] Voice chat functionality
- [ ] Mobile app version
- [ ] Admin dashboard for analytics
- [ ] Payment integration (for web shop)
- [ ] Appointment booking system (for dental clinic)
- [ ] Integration with third-party services

---

**Happy Coding! 🚀**
