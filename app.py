# 
# app.py
# 09/30/2025
#
# This program creates and configures the Flask application, sets up 
# Flask-SocketIO for real-time communication, and defines the routes that link 
# to your HTML templates. When a user first visits, app.py. serves login.html 
# (from the templates/ folder), where they can choose a username. After logging 
# in, the app routes them to index.html, which loads the chat interface. 
# The backend listens for events (like when a user sends a message) and then 
# broadcasts those messages to all connected clients, working together with 
# chat.js inside the static/js/ folder. Styling for the chat interface is 
# pulled from style.css in static/css/.



from flask import Flask, render_template, request, redirect, url_for, session
from flask_socketio import SocketIO, send


# create flask app and configure it
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!123' # Replace with a secure key in production
socketio = SocketIO(app)


@app.route('/')
def login():
    # default: render login.html
    # this is where the user picks a username before entering the chat
    return render_template('login.html')
    



@app.route('/chat', methods=['POST'])
def chat():
    # after user submits username in login.html redirect them to the 
    # index.html(chat interface). Username is stored in session for identifying
    # messages.
    username = request.form.get('username')
    if not username:
        return redirect(url_for('login'))
    session['username'] = username
    return render_template('index.html', username=username)
    
    
@socketio.on('message')
def handle_message(msg):
    # listen for a message event from the client (chat.js)
    # Prefixs message with the username from session.
    # Broadcasts message to connected to all users.
    username = session.get('username', 'Anonymous')
    full_msg = f"{username}: {msg}"
    print(f"Message delivered: {full_msg}")
    send(full_msg, broadcast=True)


@socketio.on('connect')
def handle_connect():
    # Triggered when a new client connects.
    # Sends a simple notification to everyone.
    
    print("A user connected") # log to console
    send("A new user has joined the chat! ", broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    # Triggered when a client disconnects.
    
    print("A user disconnected")
    send("A user has left the chat!", broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)
    
    
    