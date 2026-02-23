"""
📱 ARIVU MOBILE WEB INTERFACE
==============================
Mobile-friendly web UI for Arivu

Features:
- Touch-friendly design
- Voice input
- Quick actions
- Dark mode
- Responsive
"""
from flask import Flask, render_template_string, request, jsonify
import logging

logger = logging.getLogger("arivu.mobile")

app = Flask(__name__)

# HTML Template - Mobile Friendly
MOBILE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Arivu - AI Assistant</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        :root {
            --primary: #00d4ff;
            --bg: #0a0a0f;
            --surface: #1a1a2e;
            --text: #ffffff;
            --text-dim: #888;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        
        /* Header */
        header {
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            padding: 20px;
            text-align: center;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        
        header h1 {
            font-size: 24px;
            color: var(--primary);
        }
        
        /* Chat Area */
        #chat {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 15px;
        }
        
        .message {
            max-width: 80%;
            padding: 15px 20px;
            border-radius: 20px;
            font-size: 16px;
            line-height: 1.5;
            word-wrap: break-word;
        }
        
        .message.user {
            align-self: flex-end;
            background: var(--primary);
            color: #000;
            border-bottom-right-radius: 5px;
        }
        
        .message.arivu {
            align-self: flex-start;
            background: var(--surface);
            border-bottom-left-radius: 5px;
        }
        
        .message .time {
            font-size: 11px;
            opacity: 0.6;
            margin-top: 5px;
        }
        
        /* Input Area */
        .input-area {
            background: var(--surface);
            padding: 15px;
            display: flex;
            gap: 10px;
            align-items: center;
        }
        
        #messageInput {
            flex: 1;
            padding: 15px 20px;
            border: none;
            border-radius: 25px;
            background: rgba(255,255,255,0.1);
            color: var(--text);
            font-size: 16px;
        }
        
        #messageInput::placeholder {
            color: var(--text-dim);
        }
        
        button {
            width: 50px;
            height: 50px;
            border: none;
            border-radius: 50%;
            background: var(--primary);
            color: #000;
            font-size: 20px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        button:active {
            transform: scale(0.95);
        }
        
        /* Quick Actions */
        .quick-actions {
            display: flex;
            gap: 10px;
            padding: 10px 20px;
            overflow-x: auto;
            background: var(--surface);
        }
        
        .quick-action {
            padding: 10px 20px;
            border-radius: 20px;
            background: rgba(255,255,255,0.1);
            color: var(--text);
            font-size: 14px;
            white-space: nowrap;
            border: none;
            cursor: pointer;
        }
        
        .quick-action:active {
            background: var(--primary);
            color: #000;
        }
        
        /* Status */
        .status {
            text-align: center;
            padding: 10px;
            font-size: 12px;
            color: var(--text-dim);
        }
        
        /* Voice animation */
        .listening {
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
    </style>
</head>
<body>
    <header>
        <h1>🧠 Arivu</h1>
    </header>
    
    <div class="quick-actions">
        <button class="quick-action" onclick="sendQuick('What time is it?')">⏰ Time</button>
        <button class="quick-action" onclick="sendQuick('How are you?')">😊 How are you</button>
        <button class="quick-action" onclick="sendQuick('Tell me a joke')">😂 Joke</button>
        <button class="quick-action" onclick="sendQuick('What can you do?')">ℹ️ Help</button>
        <button class="quick-action" onclick="sendQuick('Tell me about yourself')">👤 About</button>
    </div>
    
    <div id="chat">
        <div class="message arivu">
            Hello! I'm Arivu, your AI assistant. How can I help you today?
            <div class="time">Just now</div>
        </div>
    </div>
    
    <div class="input-area">
        <input type="text" id="messageInput" placeholder="Type a message..." autocomplete="off">
        <button onclick="sendMessage()">➤</button>
    </div>
    
    <div class="status">
        <span id="statusText">Ready</span>
    </div>
    
    <script>
        const chat = document.getElementById('chat');
        const input = document.getElementById('messageInput');
        const statusText = document.getElementById('statusText');
        
        function addMessage(text, isUser = false) {
            const div = document.createElement('div');
            div.className = 'message ' + (isUser ? 'user' : 'arivu');
            div.innerHTML = text + '<div class="time">' + new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}) + '</div>';
            chat.appendChild(div);
            chat.scrollTop = chat.scrollHeight;
        }
        
        async function sendMessage() {
            const text = input.value.trim();
            if (!text) return;
            
            addMessage(text, true);
            input.value = '';
            statusText.textContent = 'Thinking...';
            
            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({message: text})
                });
                
                const data = await response.json();
                addMessage(data.response);
                statusText.textContent = 'Ready';
            } catch (e) {
                addMessage('Sorry, something went wrong.');
                statusText.textContent = 'Error';
            }
        }
        
        function sendQuick(text) {
            input.value = text;
            sendMessage();
        }
        
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });
        
        // Voice input (Web Speech API)
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            const recognition = new SpeechRecognition();
            recognition.continuous = false;
            recognition.interimResults = false;
            
            recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                input.value = transcript;
                sendMessage();
            };
            
            recognition.onerror = () => {
                statusText.textContent = 'Voice error';
            };
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    """Mobile home page"""
    return render_template_string(MOBILE_HTML)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint"""
    data = request.json
    user_message = data.get('message', '')
    
    # This would connect to your AI
    # For now, simple responses
    responses = {
        'hello': 'Hello! How can I help you today?',
        'how are you': "I'm doing great! Ready to help you with anything you need.",
        'what time': f"It's currently {datetime.now().strftime('%I:%M %p')}",
        'joke': "Why don't scientists trust atoms? Because they make up everything! 😄",
        'help': "I can help you with: coding, research, writing, automation, deployment, and more! Just ask.",
        'about': "I'm Arivu, an AI assistant built by Bala. I'm designed to be helpful, autonomous, and always learning!"
    }
    
    user_lower = user_message.lower()
    response = "I'm here to help! What would you like to know?"
    
    for key, value in responses.items():
        if key in user_lower:
            response = value
            break
    
    return jsonify({'response': response})

from datetime import datetime

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
