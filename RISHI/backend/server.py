from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

# Add current directory to path
sys.path.append(os.path.dirname(__file__))
from database import init_database, add_contact, get_visitor_count, increment_visitor_count, get_all_contacts, delete_contact

# Serve frontend files from the parent directory (where HTML/CSS/JS live)
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..')

app = Flask(__name__, static_folder=FRONTEND_DIR)
CORS(app)

# Initialize database on startup
init_database()

# Serve static files
@app.route('/')
def index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/admin')
def admin():
    """Serve the Netflix-themed admin dashboard"""
    return send_from_directory(FRONTEND_DIR, 'admin.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(FRONTEND_DIR, path)

# API Routes
@app.route('/api/contact', methods=['POST'])
def contact():
    """Handle contact form submissions"""
    try:
        data = request.get_json()
        
        # Validate input
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message = data.get('message', '').strip()
        
        if not name or not email or not message:
            return jsonify({'error': 'All fields are required', 'success': False}), 400
        
        # Basic email validation
        if '@' not in email or '.' not in email:
            return jsonify({'error': 'Invalid email address', 'success': False}), 400
        
        # Save to database
        success = add_contact(name, email, message)
        
        if success:
            return jsonify({
                'message': 'Message sent successfully! I will get back to you soon.',
                'success': True
            }), 200
        else:
            return jsonify({'error': 'Failed to save message. Please try again.', 'success': False}), 500
            
    except Exception as e:
        print(f"Error in contact endpoint: {e}")
        return jsonify({'error': 'Internal server error', 'success': False}), 500

@app.route('/api/stats', methods=['GET'])
def stats():
    """Return visitor statistics"""
    try:
        # Increment visitor count on each visit
        visitor_count = increment_visitor_count()
        
        return jsonify({
            'visitors': visitor_count,
            'success': True
        }), 200
        
    except Exception as e:
        print(f"Error in stats endpoint: {e}")
        return jsonify({'error': 'Internal server error', 'success': False}), 500

@app.route('/api/messages', methods=['GET'])
def messages():
    """Return all contact messages as JSON"""
    try:
        contacts = get_all_contacts()
        messages_list = []
        for c in contacts:
            messages_list.append({
                'id': c['id'],
                'name': c['name'],
                'email': c['email'],
                'message': c['message'],
                'created_at': c['created_at']
            })
        return jsonify({
            'messages': messages_list,
            'total': len(messages_list),
            'success': True
        }), 200
    except Exception as e:
        print(f"Error in messages endpoint: {e}")
        return jsonify({'error': 'Internal server error', 'success': False}), 500

@app.route('/api/messages/<int:msg_id>', methods=['DELETE'])
def delete_message(msg_id):
    """Delete a contact message by ID"""
    try:
        success = delete_contact(msg_id)
        if success:
            return jsonify({'success': True, 'message': 'Message deleted'}), 200
        else:
            return jsonify({'success': False, 'error': 'Message not found'}), 404
    except Exception as e:
        print(f"Error deleting message: {e}")
        return jsonify({'error': 'Internal server error', 'success': False}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Server is running'
    }), 200

if __name__ == '__main__':
    print("\n" + "="*60)
    print("Starting Anuj DM's Portfolio Server")
    print("="*60)
    print("Local:   http://localhost:5000")
    print("Network: http://127.0.0.1:5000")
    print("Admin:   http://localhost:5000/admin")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
