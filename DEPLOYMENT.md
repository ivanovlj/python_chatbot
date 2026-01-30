# Deployment Guide

## Local Testing Checklist

Before deploying, ensure:
- [ ] Backend runs without errors: `python app.py`
- [ ] Frontend loads in browser
- [ ] Chatbot responds to messages
- [ ] Clear history works
- [ ] Domain switching works (edit .env, restart backend)
- [ ] No CORS errors in browser console
- [ ] No API errors for valid OpenAI key

## Production Deployment Options

### Option 1: Heroku (Recommended for Beginners)

#### Deploy Backend to Heroku

1. **Create Heroku account** at https://heroku.com

2. **Install Heroku CLI**:
   ```bash
   # Windows: Download from https://devcenter.heroku.com/articles/heroku-cli
   # Or use: choco install heroku-cli (with Chocolatey)
   ```

3. **Create `Procfile`** in backend folder:
   ```
   web: python app.py
   ```

4. **Create `runtime.txt`** in backend folder:
   ```
   python-3.10.11
   ```

5. **Deploy**:
   ```bash
   cd backend
   heroku login
   heroku create your-chatbot-name
   heroku config:set OPENAI_API_KEY=sk-your-key-here
   heroku config:set DOMAIN_TYPE=dental_clinic
   git push heroku main
   ```

6. **Deploy Frontend**:
   - Use Netlify/Vercel (see Option 3)
   - Or update `script.js` to use your Heroku URL:
     ```javascript
     const API_BASE_URL = 'https://your-chatbot-name.herokuapp.com/api';
     ```

### Option 2: AWS (EC2)

1. **Launch EC2 Instance**:
   - Choose Ubuntu 20.04 LTS
   - Create security group allowing ports 22, 80, 5000, 443

2. **Connect and Setup**:
   ```bash
   ssh -i your-key.pem ec2-user@your-instance-ip
   
   # Update system
   sudo apt-get update
   sudo apt-get upgrade
   
   # Install Python and dependencies
   sudo apt-get install python3-pip python3-venv
   
   # Clone/upload your project
   # Install backend
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Setup Environment**:
   ```bash
   # Create .env file
   nano .env
   # Add your keys
   ```

4. **Run with Gunicorn** (production server):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

5. **Setup Nginx** (reverse proxy):
   ```bash
   sudo apt-get install nginx
   # Configure nginx to proxy requests to gunicorn
   ```

### Option 3: Vercel/Netlify (Frontend Only)

1. **Host Frontend on Vercel**:
   ```bash
   # Install Vercel CLI
   npm install -g vercel
   
   # From frontend directory
   vercel
   ```

2. **Update Backend URL** in `frontend/script.js`:
   ```javascript
   const API_BASE_URL = 'https://your-heroku-backend.herokuapp.com/api';
   ```

### Option 4: Docker Deployment

1. **Create `Dockerfile`** in backend:
   ```dockerfile
   FROM python:3.10-slim
   
   WORKDIR /app
   
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   
   COPY . .
   
   ENV FLASK_APP=app.py
   ENV OPENAI_API_KEY=$OPENAI_API_KEY
   ENV DOMAIN_TYPE=dental_clinic
   
   CMD ["flask", "run", "--host=0.0.0.0"]
   ```

2. **Build and Run**:
   ```bash
   docker build -t chatbot .
   docker run -e OPENAI_API_KEY=sk-your-key -p 5000:5000 chatbot
   ```

3. **Deploy to Docker Hub/Cloud Run**:
   ```bash
   docker push your-username/chatbot
   # Then deploy using cloud platform's container service
   ```

## Environment-Specific Configuration

### Development
```
FLASK_ENV=development
FLASK_DEBUG=True
MAX_TOKENS=500
```

### Production
```
FLASK_ENV=production
FLASK_DEBUG=False
MAX_TOKENS=300
```

## Database Migration (Optional)

For production with persistent data, replace in-memory storage:

```python
# backend/models.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Conversation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100), nullable=False)
    messages = db.Column(db.JSON, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

Then use in app.py instead of `conversation_history`.

## Performance Optimization

### Backend
- Add caching: `pip install flask-caching`
- Use async: `pip install gevent`
- Implement rate limiting: `pip install Flask-Limiter`
- Database indexing for queries

### Frontend
- Minify CSS/JS
- Lazy load resources
- Implement PWA features
- Service workers for offline support

## Monitoring & Logging

Add to `backend/app.py`:

```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('app.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s'
    ))
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
```

## SSL/HTTPS Setup

For Heroku:
```bash
heroku certs:auto:enable
```

For AWS/self-hosted:
- Use Let's Encrypt (free)
- Use Nginx for SSL termination

## Backup & Recovery

1. **Database Backups**:
   - Daily automated backups
   - Test restore procedures

2. **Configuration Backups**:
   - Keep .env in secure location
   - Use secret manager (AWS Secrets Manager, HashiCorp Vault)

3. **Version Control**:
   - Never commit .env files
   - Use .gitignore

## Cost Estimates

| Service | Free Tier | Production Cost |
|---------|-----------|-----------------|
| Heroku | $0/month* | $7-50/month |
| AWS EC2 | 12 months free | $5-20/month |
| Vercel | Unlimited free | $0-20/month |
| OpenAI API | $18 free credits | ~$0.002 per request |

*Heroku free tier was discontinued (Nov 2022)

## Monitoring Checklist

- [ ] API response times
- [ ] Error rates
- [ ] OpenAI API usage and costs
- [ ] Backend uptime
- [ ] Frontend performance (load time)
- [ ] User conversation quality

## Support & Troubleshooting

1. Check application logs
2. Monitor OpenAI API status
3. Review security settings
4. Test endpoints with curl/Postman
5. Use browser DevTools for frontend issues

---

**Ready to go live? Pick a deployment option and follow the steps above!**
