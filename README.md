ASL Hand Sign Recognition System

A real-time hand sign detection app that recognizes American Sign Language (ASL) letters and gestures using your webcam. Speak with your hands — literally.

✨ Features
Real-time webcam detection – Show ASL signs to your camera and see them recognized instantly

Image upload – Upload single or multiple images for sign recognition

Build sentences – Combine detected signs into sentences and have them spoken aloud

Text-to-speech – Converts sign sequences into spoken English

Activity logging – Automatically saves all recognized signs with timestamps

🚀 Quick Start
Prerequisites
Python 3.8 or higher

Webcam

Installation
Clone the repository

bash
git clone https://github.com/Anuragsingh20244/hand-sign-recognition.git
cd hand-sign-recognition
Install dependencies

bash
pip install -r requirements.txt
Run the app

bash
python main.py
Or just double-click run.bat (Windows)

📸 How to Use
Start the webcam – Click "Start webcam"

Make a sign – Show an ASL letter (A-Z) to your camera

Add to sentence – Click "Add" to build your message

Speak it – Click "Speak" to hear your sentence aloud

You can also upload images instead of using the webcam.

🤟 Supported Signs
ASL Alphabet: All letters A through Z

Works best with clear lighting and a plain background

🛠️ Tech Stack

OpenCV – Computer vision and image processing

MediaPipe – Hand landmark detection

Tkinter – Desktop GUI

pyttsx3 – Text-to-speech engine

📁 Project Structure

text
hand-sign-recognition/

├── main.py              # Main application

├── config.py           # Configuration settings

├── requirements.txt    # Python dependencies

├── logs/              # Session logs

└── uploaded_images/   # Uploaded image storage

🤝 Contributing
Found a bug or have an idea? Feel free to open an issue or submit a pull request.

📄 License
MIT

