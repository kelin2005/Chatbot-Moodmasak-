"""
MoodMasak Web Application - Flask Backend
Web-based chatbot untuk rekomendasi resep berdasarkan mood dan cuaca
"""

import os
import sys
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from datetime import datetime
import secrets

# Import chatbot modules
from chatbot import MoodMasakChatbot, WeatherService

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
CORS(app)

# Store chatbot instances per session
chatbot_instances = {}

def get_chatbot(session_id):
    """Get or create chatbot instance for session"""
    if session_id not in chatbot_instances:
        chatbot_instances[session_id] = MoodMasakChatbot()
    return chatbot_instances[session_id]

@app.route('/')
def index():
    """Render main page"""
    # Generate session ID if not exists
    if 'session_id' not in session:
        session['session_id'] = secrets.token_hex(16)
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Get session ID
        session_id = session.get('session_id')
        if not session_id:
            session_id = secrets.token_hex(16)
            session['session_id'] = session_id
        
        # Get chatbot instance
        chatbot = get_chatbot(session_id)
        
        # Generate response
        response = chatbot.generate_response(user_message)
        
        # Check for exit command
        if response == "exit":
            # Clean up session
            if session_id in chatbot_instances:
                del chatbot_instances[session_id]
            return jsonify({
                'response': 'Terima kasih sudah menggunakan MoodMasak! Selamat memasak! 👋',
                'exit': True
            })
        
        return jsonify({
            'response': response,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """Get current weather"""
    try:
        city = request.args.get('city', 'Jakarta')
        weather_service = WeatherService()
        weather_data = weather_service.get_weather(city)
        
        if weather_data:
            return jsonify({
                'success': True,
                'data': weather_data,
                'formatted': weather_service.format_weather_info(weather_data)
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Could not fetch weather data'
            }), 500
            
    except Exception as e:
        print(f"Error in weather endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/reset', methods=['POST'])
def reset_conversation():
    """Reset conversation"""
    try:
        session_id = session.get('session_id')
        if session_id and session_id in chatbot_instances:
            chatbot_instances[session_id].reset_conversation()
            return jsonify({'success': True, 'message': 'Conversation reset'})
        return jsonify({'success': True, 'message': 'No active conversation'})
    except Exception as e:
        print(f"Error in reset endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    """Get recipes by category or search"""
    try:
        from recipe_dataset import (
            get_all_categories,
            get_recipes_by_category,
            search_recipes,
            RECIPE_DATABASE
        )
        
        category = request.args.get('category')
        search = request.args.get('search')
        
        if category:
            recipes = get_recipes_by_category(category)
        elif search:
            recipes = search_recipes(search)
        else:
            recipes = RECIPE_DATABASE
        
        return jsonify({
            'success': True,
            'recipes': recipes,
            'count': len(recipes)
        })
        
    except Exception as e:
        print(f"Error in recipes endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all recipe categories"""
    try:
        from recipe_dataset import get_all_categories
        categories = get_all_categories()
        return jsonify({
            'success': True,
            'categories': categories
        })
    except Exception as e:
        print(f"Error in categories endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'active_sessions': len(chatbot_instances)
    })

if __name__ == '__main__':
    # Create templates and static directories if they don't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    print("🚀 Starting MoodMasak Web Application...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("Press CTRL+C to stop the server")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
