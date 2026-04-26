🎙️ NOVA – Personal Desktop Voice Assistant
📌 Overview

NOVA is a Python-based intelligent desktop voice assistant designed to simplify everyday computer tasks using voice commands. It combines speech recognition, automation, and system control to provide a hands-free and efficient user experience.

The assistant listens to user commands, processes them, and performs actions such as playing music, opening applications, and fetching real-time information like weather updates. NOVA enhances human-computer interaction by making it more natural and interactive.

🚀 Features
🎤 Speech Recognition – Converts spoken words into text commands
🔊 Text-to-Speech – Responds with voice output
🎵 Music Playback – Plays songs from local storage
💻 System Automation – Opens apps and performs tasks
🌦️ Weather Detection – Fetches real-time weather of any city or country
⏰ Real-Time Interaction – Executes commands instantly
🧠 AI-Based Processing – Understands and processes user input
🌦️ Weather Detection Feature

NOVA can provide live weather updates for any city or country using online APIs.

🔹 How it works:
User gives a voice command like:
“What’s the weather in London?”
“Tell me weather of Delhi”
NOVA extracts the location from the command
It sends a request to a weather API
Receives temperature, humidity, and conditions
Speaks the result back to the user
🔹 Example Output:

“The current temperature in Kolkata is 32°C with scattered clouds.”

🛠️ Technologies Used
Python
SpeechRecognition
pyttsx3
OpenCV (cv2) (optional)
face_recognition (optional)
NumPy
MySQL (optional)
Requests (API calls)

NOVA
/
│── nova.py
│── weather_module.py
│── database/
│── music/
│── models/
│── README.md

🔮 Future Enhancements
GUI interface
Smart home integration
Advanced AI conversation
Multi-language support
News & stock updates