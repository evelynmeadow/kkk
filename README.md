# SMS Verification Flask App

A Flask-based SMS verification service that can be deployed to Render or other cloud platforms.

## Features

- Web interface for requesting verification codes
- SMS webhook endpoint for Twilio integration
- API endpoints for verification and status checking
- Support for WhatsApp, TikTok, Facebook, and Instagram verification

## Files Included

- `main.py` - Main Flask application with all routes
- `requirements.txt` - Python dependencies
- `Procfile` - Deployment configuration for Render/Heroku
- `.gitignore` - Git ignore file for Python projects
- `README.md` - This documentation

## Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   python main.py
   ```

3. Visit `http://localhost:5000` to see the web interface

## Deployment to Render

1. Push this code to a GitHub repository
2. Connect your GitHub repo to Render
3. Set the build command: `pip install -r requirements.txt`
4. Set the start command: `gunicorn main:app`
5. Add environment variables if needed (TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, etc.)

## API Endpoints

- `GET /` - Web interface
- `POST /request-code` - Request verification code (form submission)
- `POST /sms` - Twilio SMS webhook endpoint
- `POST /api/verify` - Verify a code (JSON API)
- `GET /api/status` - Service status

## Environment Variables

For production deployment, set these environment variables:

- `TWILIO_ACCOUNT_SID` - Your Twilio Account SID
- `TWILIO_AUTH_TOKEN` - Your Twilio Auth Token
- `TWILIO_PHONE_NUMBER` - Your Twilio phone number (+19388674120)
- `PORT` - Port to run the app (automatically set by Render)

## Twilio Integration

To enable real SMS sending, uncomment and configure the Twilio integration in the `request_code()` function in `main.py`.

Example Twilio integration:
```python
from twilio.rest import Client

client = Client(account_sid, auth_token)
message = client.messages.create(
    body=f"Your {service} verification code is: {code}",
    from_='+19388674120',  # Your Twilio phone number
    to=phone
)
```