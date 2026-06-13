# Video Support Platform

A real-time video support platform built using Flask, Socket.IO, and WebRTC. The platform enables users and support agents to connect instantly through video calls, chat messaging, and screen sharing for efficient remote assistance.

## Features

* Real-time video calling using WebRTC
* Live text chat between users and support agents
* Screen sharing for remote troubleshooting
* Mute and unmute microphone
* Camera on/off controls
* Secure room-based communication
* Responsive and modern user interface
* Real-time signaling using Socket.IO

## Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript
* WebRTC

### Backend

* Python
* Flask
* Flask-SocketIO

### Deployment

* Render
* Gunicorn
* Eventlet

## Project Structure

```text
video-support-platform/
│
├── app.py
├── requirements.txt
├── static/
│   ├── css/
│   ├── js/
│
├── templates/
│   ├── home.html
│   ├── room.html
│
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/video-support-platform.git
cd video-support-platform
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Usage

1. Create or join a support room.
2. Allow camera and microphone permissions.
3. Start a video call with another participant.
4. Exchange messages using the built-in chat system.
5. Share your screen for remote assistance if required.
6. End the call when the support session is completed.

## Screen Sharing

The platform supports browser-based screen sharing using the WebRTC Display Media API.

Users can:

* Share the entire screen
* Share a specific application window
* Share a browser tab

## Future Enhancements

* AI-powered support assistant
* Meeting recording
* File sharing
* Authentication and authorization
* Multi-user conferencing
* Chat history storage
* Analytics dashboard
* End-to-end encryption

## Deployment

The application can be deployed on:

* Render
* Railway
* AWS
* DigitalOcean
* Azure

Recommended production server:

```bash
gunicorn --worker-class eventlet -w 1 app:app
```

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Push to your branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.

## Author

Developed as a real-time remote support solution using Flask, Socket.IO, and WebRTC.
