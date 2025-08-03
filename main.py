from flask import Flask, request, jsonify
import os
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# In-memory storage for demo purposes
verification_codes = {}

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>SMS Verification Service</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }
            .container { background: #f5f5f5; padding: 20px; border-radius: 8px; }
            .code-display { background: white; padding: 15px; margin: 10px 0; border-radius: 5px; font-size: 24px; text-align: center; }
            button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #0056b3; }
            input { padding: 10px; margin: 5px; border: 1px solid #ddd; border-radius: 4px; width: 200px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>SMS Verification Service</h1>
            <p>Live SMS verification for WhatsApp, TikTok, Facebook, and Instagram</p>
            
            <div>
                <h3>Request Verification Code</h3>
                <form action="/request-code" method="post">
                    <div>
                        <label>Service:</label><br>
                        <select name="service" required>
                            <option value="whatsapp">WhatsApp</option>
                            <option value="tiktok">TikTok</option>
                            <option value="facebook">Facebook</option>
                            <option value="instagram">Instagram</option>
                        </select>
                    </div><br>
                    
                    <div>
                        <label>Phone Number (with country code):</label><br>
                        <input type="tel" name="phone" placeholder="+2347082477330" required>
                    </div><br>
                    
                    <button type="submit">Request Verification Code</button>
                </form>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/request-code', methods=['POST'])
def request_code():
    service = request.form.get('service')
    phone = request.form.get('phone')
    
    # Generate 6-digit verification code
    code = str(random.randint(100000, 999999))
    
    # Store code with expiration (5 minutes)
    expiration = datetime.now() + timedelta(minutes=5)
    verification_codes[phone] = {
        'code': code,
        'service': service,
        'expires': expiration
    }
    
    # In a real app, you would send SMS here using Twilio
    # Example Twilio integration (uncomment to enable):
    """
    from twilio.rest import Client
    
    account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
    auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
    twilio_phone = '+19388674120'  # Your Twilio phone number
    
    if account_sid and auth_token:
        client = Client(account_sid, auth_token)
        message = client.messages.create(
            body=f"Your {service} verification code is: {code}. Expires in 5 minutes.",
            from_=twilio_phone,
            to=phone
        )
        print(f"SMS sent successfully. SID: {message.sid}")
    """
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Verification Code</title>
        <style>
            body {{ font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }}
            .container {{ background: #f5f5f5; padding: 20px; border-radius: 8px; }}
            .code-display {{ background: white; padding: 15px; margin: 10px 0; border-radius: 5px; font-size: 24px; text-align: center; font-weight: bold; }}
            .success {{ color: #28a745; }}
            a {{ color: #007bff; text-decoration: none; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1 class="success">Verification Code Generated!</h1>
            <p>Service: <strong>{service.title()}</strong></p>
            <p>Phone: <strong>{phone}</strong></p>
            
            <div class="code-display">
                {code}
            </div>
            
            <p>This code expires in 5 minutes.</p>
            <p><em>Note: In production, this code would be sent via SMS to your phone.</em></p>
            
            <a href="/">← Request Another Code</a>
        </div>
    </body>
    </html>
    '''

@app.route('/sms', methods=['POST'])
def sms_webhook():
    """
    Twilio SMS webhook endpoint
    This endpoint receives SMS messages sent to your Twilio number
    """
    # Get the message body and sender
    message_body = request.form.get('Body', '').strip()
    from_number = request.form.get('From', '')
    
    # Log the received message
    print(f"Received SMS from {from_number}: {message_body}")
    
    # You can process the incoming SMS here
    # For example, verify codes, handle replies, etc.
    
    # Respond with TwiML (optional)
    response = '''<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Message>Thank you for your message. Your verification code has been processed.</Message>
    </Response>'''
    
    return response, 200, {'Content-Type': 'text/xml'}

@app.route('/api/verify', methods=['POST'])
def verify_code():
    """
    API endpoint to verify a code
    """
    data = request.get_json()
    phone = data.get('phone')
    code = data.get('code')
    
    if phone in verification_codes:
        stored_data = verification_codes[phone]
        if datetime.now() < stored_data['expires'] and stored_data['code'] == code:
            # Code is valid
            del verification_codes[phone]  # Remove used code
            return jsonify({'success': True, 'message': 'Code verified successfully'})
        else:
            return jsonify({'success': False, 'message': 'Invalid or expired code'}), 400
    else:
        return jsonify({'success': False, 'message': 'No code found for this number'}), 404

@app.route('/api/status')
def status():
    """
    API endpoint to check service status
    """
    return jsonify({
        'status': 'online',
        'timestamp': datetime.now().isoformat(),
        'active_codes': len(verification_codes)
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)