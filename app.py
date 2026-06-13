from flask import Flask, render_template, redirect, url_for, request
from flask_socketio import SocketIO, emit, join_room
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secretkey'

socketio = SocketIO(app, cors_allowed_origins="*")

# Store sessions in memory
sessions = {}

# -------------------------
# Home Page
# -------------------------
@app.route('/')
def home():
    return render_template('login.html')

# -------------------------
# Agent Dashboard
# -------------------------
@app.route('/agent')
def agent():
    return render_template('agent.html')

# -------------------------
# Customer Join Page
# -------------------------
@app.route('/join')
def join():
    return render_template('join.html')

# -------------------------
# Create Session
# -------------------------
@app.route('/create_session')
def create_session():

    room_id = str(uuid.uuid4())[:8]

    sessions[room_id] = {
        "messages": [],
        "status": "active"
    }

    return redirect(
        url_for(
            'room',
            room_id=room_id,
            role="agent"
        )
    )

# -------------------------
# Room
# -------------------------
@app.route('/room/<room_id>')
def room(room_id):

    role = request.args.get(
        "role",
        "customer"
    )

    if room_id not in sessions:
        return "Room Not Found"

    return render_template(
        'room.html',
        room_id=room_id,
        role=role
    )

# -------------------------
# Chat Messages
# -------------------------
@socketio.on('message')
def handle_message(data):

    room = data['room']
    msg = data['message']

    if room in sessions:
        sessions[room]["messages"].append(msg)

    emit(
        'message',
        msg,
        room=room
    )

# -------------------------
# Join Room
# -------------------------
@socketio.on('join')
def handle_join(data):

    room = data['room']

    join_room(room)

    emit(
        'user_joined',
        {},
        room=room,
        include_self=False
    )

# -------------------------
# WebRTC Offer
# -------------------------
@socketio.on('offer')
def handle_offer(data):

    emit(
        'offer',
        data,
        room=data['room'],
        include_self=False
    )

# -------------------------
# WebRTC Answer
# -------------------------
@socketio.on('answer')
def handle_answer(data):

    emit(
        'answer',
        data,
        room=data['room'],
        include_self=False
    )

# -------------------------
# ICE Candidate
# -------------------------
@socketio.on('ice-candidate')
def handle_candidate(data):

    emit(
        'ice-candidate',
        data,
        room=data['room'],
        include_self=False
    )

# -------------------------
# Run App
# -------------------------
if __name__ == "__main__":
    socketio.run(
        app,
        debug=True
    )