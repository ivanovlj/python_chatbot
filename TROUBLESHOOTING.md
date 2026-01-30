# Troubleshooting Guide

Encounter an issue? Find the solution here.

---

## Backend Issues

### ❌ "ModuleNotFoundError: No module named 'flask'"

**Cause:** Virtual environment not activated or dependencies not installed.

**Solutions:**

1. **Activate Virtual Environment:**
   ```bash
   # Windows
   backend\venv\Scripts\activate
   
   # macOS/Linux
   source backend/venv/bin/activate
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Installation:**
   ```bash
   pip list | grep Flask
   ```

---

### ❌ "OPENAI_API_KEY environment variable is not set"

**Cause:** .env file missing or API key not configured.

**Solutions:**

1. **Create .env file in backend folder:**
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   DOMAIN_TYPE=dental_clinic
   FLASK_ENV=development
   FLASK_DEBUG=True
   ```

2. **Verify File Location:**
   - Must be in: `python-chatbot/backend/.env`
   - Not in backend subfolder or parent directory

3. **Restart Backend:**
   ```bash
   # Stop with Ctrl+C, then:
   python app.py
   ```

4. **Check API Key Format:**
   - Must start with `sk-`
   - No quotes needed in .env file
   - Should be 48+ characters

---

### ❌ "AuthenticationError: Incorrect API key provided"

**Cause:** Invalid or wrong OpenAI API key.

**Solutions:**

1. **Verify Your API Key:**
   - Go to https://platform.openai.com/account/api-keys
   - Copy the exact key (be careful with spaces)
   - Make sure it's not expired or revoked

2. **Check .env Format:**
   ```
   # ✅ Correct
   OPENAI_API_KEY=sk-your-key-here
   
   # ❌ Wrong
   OPENAI_API_KEY="sk-your-key-here"  (remove quotes)
   OPENAI_API_KEY = sk-your-key-here  (no spaces around =)
   ```

3. **Confirm API Access:**
   - Log into OpenAI dashboard
   - Check if account has API credits
   - Verify no spending limits reached

---

### ❌ "Port 5000 is already in use"

**Cause:** Another application using port 5000.

**Solutions:**

1. **Find Process Using Port (Windows):**
   ```bash
   netstat -ano | findstr :5000
   # Then kill it:
   taskkill /PID <PID> /F
   ```

2. **Find Process Using Port (macOS/Linux):**
   ```bash
   lsof -i :5000
   kill -9 <PID>
   ```

3. **Use Different Port:**
   Edit `backend/app.py`, change last line:
   ```python
   if __name__ == '__main__':
       app.run(
           host='0.0.0.0',
           port=5001,  # Change from 5000 to 5001
           debug=app.config['DEBUG']
       )
   ```

   Then update frontend `script.js`:
   ```javascript
   const API_BASE_URL = 'http://localhost:5001/api';
   ```

---

### ❌ "Connection refused" or "Cannot connect to server"

**Cause:** Backend not running or frontend looking at wrong URL.

**Solutions:**

1. **Verify Backend is Running:**
   ```bash
   cd backend
   python app.py
   # Should show: * Running on http://0.0.0.0:5000
   ```

2. **Check Frontend URL:**
   In `frontend/script.js`, line 2:
   ```javascript
   const API_BASE_URL = 'http://localhost:5000/api';
   ```

3. **Test Backend Directly:**
   ```bash
   # In new terminal/PowerShell
   curl http://localhost:5000/health
   # Should return: {"status": "healthy", "domain_type": "..."}
   ```

---

### ❌ "RateLimitError: Rate limit exceeded"

**Cause:** Too many API requests in short time.

**Solutions:**

1. **Wait a few minutes** before trying again

2. **Check OpenAI Usage:**
   - Go to https://platform.openai.com/account/billing/usage
   - See if limits are hit
   - Set spending limits higher if needed

3. **Reduce Request Frequency:**
   - Don't spam multiple messages
   - Increase delay between requests

4. **Use Different Model:**
   In `backend/app.py`, line ~75:
   ```python
   # Try gpt-3.5-turbo-instruct (sometimes has higher limits)
   response = openai.ChatCompletion.create(
       model="gpt-3.5-turbo",  # Change model if needed
       ...
   )
   ```

---

### ❌ Slow Response Time

**Cause:** Network latency, large conversation history, or API issues.

**Solutions:**

1. **Reduce Response Length:**
   In `backend/app.py`, reduce `max_tokens`:
   ```python
   response = openai.ChatCompletion.create(
       model="gpt-3.5-turbo",
       messages=messages,
       max_tokens=200,  # Reduce from 500
       temperature=0.7
   )
   ```

2. **Check OpenAI Status:**
   - Visit https://status.openai.com
   - See if service is slow

3. **Test Connection:**
   ```bash
   ping api.openai.com
   ```

4. **Clear Conversation History:**
   - Click "Clear History" button in chat
   - Reduces tokens needed for context

---

## Frontend Issues

### ❌ "CORS error: Access to XMLHttpRequest blocked"

**Cause:** Backend and frontend running on different domains with CORS not configured.

**Solutions:**

1. **Make Sure Backend is Running:**
   ```bash
   # Terminal should show:
   # * Running on http://0.0.0.0:5000
   ```

2. **Check Frontend URL Configuration:**
   `frontend/script.js`, line 2:
   ```javascript
   const API_BASE_URL = 'http://localhost:5000/api';
   ```

3. **Verify CORS in Backend:**
   `backend/app.py` should have:
   ```python
   from flask_cors import CORS
   CORS(app)  # This enables all CORS
   ```

4. **If Using Different Machines:**
   In `frontend/script.js`:
   ```javascript
   // Instead of localhost, use actual IP:
   const API_BASE_URL = 'http://192.168.1.100:5000/api';
   ```

---

### ❌ Page not loading / blank screen

**Cause:** Browser caching, JavaScript errors, or wrong file location.

**Solutions:**

1. **Hard Refresh Browser:**
   - Windows: Ctrl+Shift+Delete
   - macOS: Cmd+Shift+Delete
   - Or clear browser cache

2. **Check Browser Console:**
   - Press F12
   - Click "Console" tab
   - Look for red error messages
   - Share error for help

3. **Verify File Location:**
   - Must be at: `python-chatbot/frontend/index.html`
   - Open via: file:// or http://localhost:8000

4. **Check JavaScript:**
   In browser console:
   ```javascript
   // Should show URL
   console.log(API_BASE_URL);
   ```

---

### ❌ Send button not working

**Cause:** Input validation, button disabled, or JavaScript error.

**Solutions:**

1. **Check Browser Console:**
   - F12 → Console tab
   - Look for errors in red

2. **Verify Backend is Running:**
   ```bash
   curl http://localhost:5000/health
   ```

3. **Check Input Field:**
   - Message must not be empty
   - Try typing something

4. **Hard Refresh:**
   - Ctrl+Shift+Delete (or Cmd+Shift+Delete on Mac)

5. **Check for Typos:**
   In `frontend/script.js`, search for `sendMessage`:
   ```javascript
   async function sendMessage(event) {
       // Should contain: fetch(`${API_BASE_URL}/chat`, ...)
   }
   ```

---

### ❌ Messages not appearing

**Cause:** API error, messages not being saved, or display issue.

**Solutions:**

1. **Open Browser Console (F12):**
   - Look for network errors
   - Check API responses

2. **Check Network Tab:**
   - F12 → Network tab
   - Send a message
   - Look for POST to `/api/chat`
   - Check response status (should be 200)

3. **Verify Message Input:**
   - Clear any special characters
   - Try simple text like "Hello"

4. **Clear Local Data:**
   ```javascript
   // In browser console:
   localStorage.clear();
   location.reload();
   ```

---

## Configuration Issues

### ❌ Can't find .env file location

**Location checklist:**
```
✅ python-chatbot/backend/.env         (CORRECT)
❌ python-chatbot/.env                 (Wrong)
❌ C:/Users/You/.env                   (Wrong)
❌ python-chatbot/backend/config/.env  (Wrong)
```

**Create it:**
1. Open `python-chatbot/backend` folder
2. Create new file: `.env`
3. Copy content from `.env.example`
4. Edit with your API key

---

### ❌ Domain type not changing

**Cause:** .env not reloading or wrong domain type name.

**Solutions:**

1. **Correct Domain Names:**
   ```
   ✅ dental_clinic
   ✅ web_shop
   ❌ dental clinic     (Wrong - use underscore)
   ❌ dentist           (Wrong - use full name)
   ❌ shop              (Wrong - use web_shop)
   ```

2. **Restart Backend:**
   ```bash
   # Stop with Ctrl+C
   # Wait 2 seconds
   python app.py  # Restart
   ```

3. **Refresh Browser:**
   - Hard refresh: Ctrl+Shift+Delete
   - Then refresh page

4. **Verify .env is read:**
   In `backend/app.py`, add debug line:
   ```python
   print(f"Domain type: {app.config['DOMAIN_TYPE']}")
   ```

---

## Database Issues (Production)

### ❌ "No module named 'sqlalchemy'"

**Solutions:**
```bash
pip install SQLAlchemy
pip install psycopg2  # For PostgreSQL
pip install mysql-connector-python  # For MySQL
```

---

### ❌ Database connection failed

**Check connection string format:**
```
PostgreSQL: postgresql://user:password@localhost:5432/chatbot_db
MySQL: mysql+pymysql://user:password@localhost:3306/chatbot_db
SQLite: sqlite:///chatbot.db
```

---

## Performance Issues

### ❌ Chatbot very slow

**Priority fixes:**
1. Reduce `max_tokens` (lines 300 → 200)
2. Check OpenAI status (https://status.openai.com)
3. Close other tabs using same internet
4. Use HTTP (not HTTPS) for local testing
5. Restart backend

---

### ❌ Browser hangs

**Cause:** Too many messages in history or large response.

**Solutions:**
1. Click "Clear History"
2. Clear browser cache (Ctrl+Shift+Delete)
3. Close other browser tabs
4. Reduce `max_tokens` in backend

---

## Deployment Issues

### ❌ Error deploying to Heroku

See DEPLOYMENT.md for detailed instructions, or:

```bash
# Check status
heroku logs -t

# Verify config
heroku config

# Check buildpacks
heroku buildpacks
```

---

## Still Having Issues?

### Debug Steps:

1. **Check logs:**
   - Backend terminal output
   - Browser console (F12)
   - Network tab (F12 → Network)

2. **Test endpoints:**
   ```bash
   curl http://localhost:5000/health
   curl -X POST http://localhost:5000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "hello", "user_id": "test"}'
   ```

3. **Verify setup:**
   - Virtual environment activated
   - .env file in correct location
   - Dependencies installed
   - Backend running

4. **Try simple test:**
   - Delete conversation history
   - Send simple message: "hi"
   - Check browser console for errors

5. **Restart everything:**
   ```bash
   # Kill backend (Ctrl+C)
   # Hard refresh frontend (Ctrl+Shift+Delete)
   # Restart backend (python app.py)
   # Refresh frontend
   ```

### Report Issues With:
- Error message (exact text)
- Steps to reproduce
- Your OS (Windows/Mac/Linux)
- Python version (`python --version`)
- Browser type (Chrome/Firefox/Safari)

---

## Quick Reference

| Issue | Quick Fix |
|-------|-----------|
| Module not found | `pip install -r requirements.txt` |
| API key error | Check .env file in backend folder |
| Connection refused | `python app.py` in backend folder |
| CORS error | Make sure backend is running |
| Port in use | Change port in app.py |
| Slow | Reduce max_tokens in app.py |
| Blank page | Hard refresh (Ctrl+Shift+Delete) |
| Domain not changing | Restart backend after editing .env |

---

**Most issues are fixed by:**
1. Hard refresh browser (Ctrl+Shift+Delete)
2. Restart backend (Ctrl+C, then python app.py)
3. Check .env file location and API key

Good luck! 🚀
