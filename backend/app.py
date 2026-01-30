"""
Main Flask application for the chatbot
"""

import os
import re
from flask import Flask, request, jsonify
from flask_cors import CORS
import openai
from config import config
from prompts import get_system_prompt

# Initialize Flask app
app = Flask(__name__)

# Load configuration
env = os.getenv('FLASK_ENV', 'development')
app.config.from_object(config[env])

# Initialize CORS
CORS(app)

# Configure OpenAI
if not app.config['OPENAI_API_KEY']:
    raise ValueError("OPENAI_API_KEY environment variable is not set")

openai.api_key = app.config['OPENAI_API_KEY']

# Store conversation history (in production, use a database)
conversation_history = {}


def get_simple_response(message: str, domain_type: str) -> str:
    """Generate simple rule-based responses without OpenAI"""
    message_lower = message.lower().strip()
    
    # Greetings
    greetings = ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening']
    if any(greet in message_lower for greet in greetings):
        if domain_type == 'dental_clinic':
            return "Hello! Welcome to our dental clinic. What service would you like to know about? We offer cleanings, whitening, implants, and emergency care."
        else:
            return "Hello! Welcome to our shop. What product would you like to explore today?"
    
    # Dental-specific
    if domain_type == 'dental_clinic':
        if any(word in message_lower for word in ['appointment', 'book', 'schedule']):
            return "You can book an appointment by calling us or using our online booking system. What day works best for you?"
        if any(word in message_lower for word in ['price', 'cost', 'how much']):
            return "Our prices vary by service. Cleaning starts at $80, whitening at $200. Would you like specific pricing?"
        if any(word in message_lower for word in ['clean', 'cleaning']):
            return "We offer professional teeth cleaning. It takes about 45 minutes. Would you like to book?"
        if any(word in message_lower for word in ['whitening', 'white', 'whiten']):
            return "Our teeth whitening service brightens your smile in just one visit. Want to schedule a consultation?"
        if any(word in message_lower for word in ['emergency', 'pain', 'hurt']):
            return "We handle dental emergencies same-day. Please call us immediately at our emergency line."
        if any(word in message_lower for word in ['implant', 'missing tooth']):
            return "We offer dental implants for missing teeth. The process takes a few months. Want more details?"
    
    # Shop-specific
    else:
        if any(word in message_lower for word in ['price', 'cost', 'how much']):
            return "Our products range from $10 to $500. What category interests you?"
        if any(word in message_lower for word in ['shipping', 'deliver']):
            return "We offer free shipping on orders over $50. Delivery takes 3-5 business days."
        if any(word in message_lower for word in ['return', 'refund']):
            return "We have a 30-day return policy. Items must be unused. Need help with a return?"
        if any(word in message_lower for word in ['product', 'item', 'buy']):
            return "We have many products available. What category are you looking for? Electronics, clothing, or home goods?"
    
    # Help/questions
    if any(word in message_lower for word in ['help', 'assist', 'support']):
        return "I'm here to help! Ask me about our services, pricing, or booking. What can I assist you with?"
    
    if '?' in message:
        if domain_type == 'dental_clinic':
            return "That's a great question! Our team can provide detailed information. What specific service interests you?"
        else:
            return "Good question! Let me know what product or service you'd like to learn about."
    
    # Thank you
    if any(word in message_lower for word in ['thank', 'thanks']):
        return "You're welcome! Let me know if you need anything else."
    
    # Goodbye
    if any(word in message_lower for word in ['bye', 'goodbye', 'see you']):
        return "Goodbye! Feel free to reach out anytime. Have a great day!"
    
    # Default response
    if domain_type == 'dental_clinic':
        return "I can help you with appointments, services, or questions about dental care. What would you like to know?"
    else:
        return "I can help you find products, answer questions about shipping, or assist with orders. How can I help?"


def get_conversation(user_id: str):
    """Get or create conversation history for a user"""
    if user_id not in conversation_history:
        conversation_history[user_id] = []
    return conversation_history[user_id]


def save_message(user_id: str, role: str, content: str):
    """Save a message to conversation history"""
    conversation = get_conversation(user_id)
    conversation.append({
        "role": role,
        "content": content
    })


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'domain_type': app.config['DOMAIN_TYPE']
    }), 200


@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint"""
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({'error': 'Missing message in request'}), 400
        
        user_message = data.get('message', '').strip()
        user_id = data.get('user_id', 'default_user')
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Get system prompt based on domain type
        system_prompt = get_system_prompt(app.config['DOMAIN_TYPE'])
        
        # Get conversation history
        conversation = get_conversation(user_id)
        
        # Add user message to history
        save_message(user_id, 'user', user_message)
        
        # Try to use OpenAI, fall back to simple responses if it fails
        try:
            # Prepare messages for OpenAI API
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            messages.extend(conversation)
            
            # Call OpenAI API
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            
            # Extract assistant response
            assistant_message = response.choices[0].message.content
        
        except (openai.error.RateLimitError, openai.error.AuthenticationError, openai.error.OpenAIError):
            # Fall back to simple responses when OpenAI fails
            assistant_message = get_simple_response(user_message, app.config['DOMAIN_TYPE'])
        
        # Save assistant response to history
        save_message(user_id, 'assistant', assistant_message)
        
        return jsonify({
            'message': assistant_message,
            'user_id': user_id,
            'domain_type': app.config['DOMAIN_TYPE']
        }), 200
    
    except Exception as e:
        # Ultimate fallback
        assistant_message = get_simple_response(data.get('message', ''), app.config['DOMAIN_TYPE'])
        return jsonify({
            'message': assistant_message,
            'user_id': user_id,
            'domain_type': app.config['DOMAIN_TYPE']
        }), 200


@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    """Clear conversation history for a user"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', 'default_user')
        
        if user_id in conversation_history:
            del conversation_history[user_id]
        
        return jsonify({
            'message': 'Conversation history cleared',
            'user_id': user_id
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.route('/api/config', methods=['GET'])
def get_config():
    """Get current configuration"""
    return jsonify({
        'domain_type': app.config['DOMAIN_TYPE'],
        'environment': app.config['FLASK_ENV']
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=app.config['DEBUG']
    )
