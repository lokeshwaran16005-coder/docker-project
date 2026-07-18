from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# Store messages in memory
messages = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/messages', methods=['GET'])
def get_messages():
    return jsonify(messages[-50:])

@app.route('/api/messages', methods=['POST'])
def send_message():
    data = request.json
    username = data.get('username', 'Anonymous')
    message = data.get('message', '')
    
    if message.strip():
        msg = {
            'username': username,
            'message': message.strip(),
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }
        messages.append(msg)
        return jsonify({'status': 'success', 'message': msg})
    return jsonify({'status': 'error', 'message': 'Message cannot be empty'}), 400

@app.route('/api/clear', methods=['POST'])
def clear_messages():
    messages.clear()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)