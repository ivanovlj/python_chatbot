# Quick Start Guide

Get your chatbot running in 5 minutes!

## Step 1: Get OpenAI API Key
1. Go to https://openai.com/api/
2. Sign up or log in
3. Navigate to API keys section
4. Create a new API key
5. Copy it (you'll need it in Step 3)

## Step 2: Setup Backend

### Windows (PowerShell)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### macOS/Linux
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Step 3: Configure Environment

1. In the `backend` folder, create a `.env` file:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   DOMAIN_TYPE=dental_clinic
   FLASK_ENV=development
   FLASK_DEBUG=True
   ```

2. Save the file

## Step 4: Run Backend

Make sure you're in the `backend` folder with venv activated:

```bash
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

## Step 5: Open Frontend

1. Open your browser
2. Go to `python-chatbot/frontend/index.html`
   - Option A: Double-click the file
   - Option B: Right-click → Open with → Your browser
   - Option C: Use Python HTTP server:
     ```bash
     cd frontend
     python -m http.server 8000
     # Then go to http://localhost:8000
     ```

## Step 6: Start Chatting!

Type a message and click Send. The chatbot should respond!

## Switching Domains

To switch from dental clinic to web shop:

1. Edit `backend/.env`
2. Change: `DOMAIN_TYPE=web_shop`
3. Restart the backend (Ctrl+C, then `python app.py`)
4. Refresh the browser

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError" | Make sure venv is activated and dependencies installed |
| "API key not found" | Check .env file has your key without quotes |
| "Connection refused" | Make sure backend is running (`python app.py`) |
| "CORS error in console" | Backend must be running before opening frontend |
| No response from chatbot | Check OpenAI API key is valid |

## Next Steps

- Customize prompts in `backend/prompts.py`
- Change styling in `frontend/styles.css`
- Add database support for production use
- Deploy to cloud (Heroku, AWS, etc.)

For detailed documentation, see [README.md](../README.md)
