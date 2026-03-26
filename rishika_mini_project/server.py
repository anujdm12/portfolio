from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

# Add current directory to path
sys.path.append(os.path.dirname(__file__))
from database import init_database, add_contact, get_visitor_count, increment_visitor_count, get_all_contacts, delete_all_contacts, get_connection

app = Flask(__name__, static_folder='.')
CORS(app)

# Initialize database on startup
init_database()

# Serve static files
@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/admin')
def admin():
    """Admin page to view all contact messages"""
    contacts = get_all_contacts()

    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard | Rishika Rajesh</title>
    <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;600;700;900&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: #141414;
            color: #f3f3f3;
            line-height: 1.6;
        }

        .admin-container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 120px 20px 50px;
        }

        .section-title {
            font-family: 'Bebas Neue', cursive;
            font-size: 3rem;
            color: #ff6b9d;
            text-align: center;
            margin-bottom: 50px;
            letter-spacing: 3px;
        }

        /* Stats Row */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-bottom: 50px;
        }

        .stat-card {
            background: #1a1a1a;
            padding: 30px;
            border-radius: 8px;
            text-align: center;
            border: 2px solid transparent;
            transition: all 0.3s;
        }

        .stat-card:hover {
            border-color: #ff6b9d;
            transform: scale(1.03);
        }

        .stat-icon {
            font-size: 2.5rem;
            margin-bottom: 12px;
        }

        .stat-value {
            font-family: 'Bebas Neue', cursive;
            font-size: 2.5rem;
            color: #ff6b9d;
            letter-spacing: 2px;
        }

        .stat-label {
            font-size: 0.9rem;
            color: #808080;
            margin-top: 5px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        /* Messages Section */
        .messages-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            flex-wrap: wrap;
            gap: 20px;
        }

        .message-count {
            font-size: 1.1rem;
            color: #808080;
        }

        .message-count span {
            color: #ff6b9d;
            font-weight: 700;
            font-size: 1.3rem;
        }

        .btn-refresh {
            padding: 10px 25px;
            background: transparent;
            color: #f3f3f3;
            border: 2px solid #ff6b9d;
            border-radius: 4px;
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            font-family: 'Inter', sans-serif;
        }

        .btn-refresh:hover {
            background: #ff6b9d;
            color: white;
        }

        .btn-delete-all {
            padding: 10px 25px;
            background: transparent;
            color: #f3f3f3;
            border: 2px solid #dc3545;
            border-radius: 4px;
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            font-family: 'Inter', sans-serif;
        }

        .btn-delete-all:hover {
            background: #dc3545;
            color: white;
        }

        .messages-list {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .message-card {
            background: #1a1a1a;
            border-radius: 8px;
            padding: 30px;
            border-left: 4px solid #ff6b9d;
            transition: all 0.3s;
        }

        .message-card:hover {
            background: #222;
            transform: translateX(5px);
        }

        .message-top {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 15px;
            flex-wrap: wrap;
            gap: 10px;
        }

        .message-sender {
            display: flex;
            flex-direction: column;
            gap: 5px;
        }

        .sender-name {
            font-size: 1.2rem;
            font-weight: 700;
            color: #f3f3f3;
        }

        .sender-email {
            font-size: 0.9rem;
            color: #ff6b9d;
        }

        .message-date {
            font-size: 0.85rem;
            color: #808080;
            white-space: nowrap;
        }

        .message-body {
            font-size: 1rem;
            color: #b3b3b3;
            line-height: 1.7;
            padding-top: 15px;
            border-top: 1px solid #333;
        }

        .message-id {
            font-size: 0.75rem;
            color: #555;
            margin-top: 12px;
        }

        .no-messages {
            text-align: center;
            padding: 80px 20px;
            color: #808080;
        }

        .no-messages h3 {
            font-family: 'Bebas Neue', cursive;
            font-size: 2rem;
            letter-spacing: 3px;
            color: #f3f3f3;
            margin-bottom: 10px;
        }

        /* Delete Button */
        .btn-delete {
            margin-top: 12px;
            padding: 6px 16px;
            background: transparent;
            color: #808080;
            border: 1px solid #333;
            border-radius: 4px;
            font-size: 0.8rem;
            cursor: pointer;
            transition: all 0.3s;
            font-family: 'Inter', sans-serif;
        }

        .btn-delete:hover {
            background: #ff6b9d;
            color: white;
            border-color: #ff6b9d;
        }

        @media (max-width: 768px) {
            .admin-container {
                padding: 100px 15px 30px;
            }

            .section-title {
                font-size: 2.5rem;
            }

            .message-card {
                padding: 20px;
            }

            .message-top {
                flex-direction: column;
            }

            .stats-grid {
                grid-template-columns: 1fr 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="admin-container">
        <h2 class="section-title">Admin Dashboard</h2>

        <!-- Stats Cards -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-icon">📬</div>
                <div class="stat-value" id="totalMessages">""" + str(len(contacts)) + """</div>
                <div class="stat-label">Total Messages</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">👁</div>
                <div class="stat-value" id="visitorCount">-</div>
                <div class="stat-label">Visitors</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">🟢</div>
                <div class="stat-value" id="serverStatus">ONLINE</div>
                <div class="stat-label">Server Status</div>
            </div>
        </div>

        <!-- Messages -->
        <div class="messages-header">
            <div>
                <h2 class="section-title" style="margin-bottom: 10px; font-size: 2rem;">Contact Messages</h2>
                <p class="message-count">Showing <span id="displayCount">""" + str(len(contacts)) + """</span> messages</p>
            </div>
            <div style="display: flex; gap: 10px;">
                <button class="btn-refresh" onclick="location.reload()">Refresh</button>
                <button class="btn-delete-all" onclick="deleteAllMessages()">Delete All</button>
            </div>
        </div>

        <div id="messagesList" class="messages-list">"""

    if len(contacts) == 0:
        html += """
            <div class="no-messages">
                <h3>No Messages Yet</h3>
                <p>Messages from the contact form will appear here.</p>
            </div>"""
    else:
        for contact in contacts:
            date = contact['created_at']
            html += f"""
            <div class="message-card">
                <div class="message-top">
                    <div class="message-sender">
                        <span class="sender-name">{contact['name']}</span>
                        <span class="sender-email">{contact['email']}</span>
                    </div>
                    <span class="message-date">{date}</span>
                </div>
                <div class="message-body">{contact['message']}</div>
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span class="message-id">#{contact['id']}</span>
                    <button class="btn-delete" onclick="deleteMessage({contact['id']})">Delete</button>
                </div>
            </div>"""

    html += """
        </div>
    </div>

    <script>
        // Load visitor count
        async function loadStats() {
            try {
                const statsRes = await fetch('/api/stats');
                const statsData = await statsRes.json();
                if (statsData.success) {
                    document.getElementById('visitorCount').textContent = statsData.visitors;
                }
            } catch (error) {
                document.getElementById('visitorCount').textContent = '-';
            }
        }

        async function deleteMessage(id) {
            if (!confirm('Delete this message?')) return;

            try {
                const res = await fetch('/api/messages/' + id, { method: 'DELETE' });
                const data = await res.json();
                if (data.success) {
                    location.reload(); // Refresh the page to show updated messages
                } else {
                    alert('Failed to delete message.');
                }
            } catch (error) {
                alert('Error deleting message.');
            }
        }

        async function deleteAllMessages() {
            if (!confirm('Are you sure you want to delete ALL messages? This action cannot be undone!')) return;

            try {
                const res = await fetch('/api/messages/delete-all', { method: 'DELETE' });
                const data = await res.json();
                if (data.success) {
                    alert('All messages deleted successfully!');
                    location.reload(); // Refresh the page to show empty messages list
                } else {
                    alert('Failed to delete messages.');
                }
            } catch (error) {
                alert('Error deleting messages.');
            }
        }

        // Load stats on page load
        loadStats();
    </script>
</body>
</html>"""

    return html

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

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
            return jsonify({'error': 'All fields are required'}), 400
        
        # Basic email validation
        if '@' not in email or '.' not in email:
            return jsonify({'error': 'Invalid email address'}), 400
        
        # Save to database
        success = add_contact(name, email, message)
        
        if success:
            return jsonify({
                'message': 'Thank you for your message! I will get back to you soon.',
                'success': True
            }), 200
        else:
            return jsonify({'error': 'Failed to save message. Please try again.'}), 500
            
    except Exception as e:
        print(f"Error in contact endpoint: {e}")
        return jsonify({'error': 'Internal server error'}), 500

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
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Server is running'
    }), 200

@app.route('/api/messages/delete-all', methods=['DELETE'])
def delete_all_messages():
    """Delete all contact messages"""
    try:
        success = delete_all_contacts()
        
        if success:
            return jsonify({
                'message': 'All messages deleted successfully',
                'success': True
            }), 200
        else:
            return jsonify({'error': 'Failed to delete messages'}), 500
            
    except Exception as e:
        print(f"Error in delete all endpoint: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/messages/<int:message_id>', methods=['DELETE'])
def delete_message(message_id):
    """Delete a specific contact message"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM contacts WHERE id = ?', (message_id,))
        
        if cursor.rowcount > 0:
            conn.commit()
            conn.close()
            return jsonify({
                'message': 'Message deleted successfully',
                'success': True
            }), 200
        else:
            conn.close()
            return jsonify({'error': 'Message not found'}), 404
            
    except Exception as e:
        print(f"Error in delete message endpoint: {e}")
        return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🍬 Starting Rishika's Portfolio Server")
    print("="*50)
    print("📍 Local:   http://localhost:5000")
    print("📍 Network: http://127.0.0.1:5000")
    print("📍 Admin:   http://localhost:5000/admin")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
