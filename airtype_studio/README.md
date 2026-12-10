# AirType Studio

**A gesture-powered virtual keyboard and local-first notepad.**

AirType Studio combines webcam-based air typing, a clickable QWERTY keyboard, quick emojis, and a notepad that saves individual JSON files to your computer.

> **Status:** Local prototype. Gesture recognition is experimental and may need tuning for different cameras, lighting, and screen layouts.

## Features
- Air typing: hover your index fingertip over a key and pinch thumb + index finger to press it.
- Clickable QWERTY keyboard, including shift, backspace, space, and enter.
- Quick emoji strip and emoji keys.
- Create, edit, save, reopen, and delete titled notes.
- Notes stored as individual UTF-8 JSON files in `SavedNotes/`.
- Responsive interface with webcam status and gesture instructions.
- Camera frames are processed in the browser, not uploaded to the Flask backend.

## Requirements
- Python 3.9+
- Chrome or Edge recommended
- Internet access to load MediaPipe browser libraries from jsDelivr
- Webcam permission for air typing (optional; on-screen keyboard works without it)

## Run on Windows
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
If PowerShell blocks activation, use Command Prompt:
```bat
.venv\Scripts\activate.bat
```
Open **http://127.0.0.1:5000**.

## Run on macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:5000**.

## Air typing
1. Open the app and select **Enable camera**.
2. Grant camera permission.
3. Keep one hand visible in the camera frame.
4. Move your index fingertip over a virtual key.
5. Pinch your thumb and index finger together to press the highlighted key.

Good lighting and a steady hand improve tracking. Mouse/touch input remains available.

## Where notes are stored
Saved notes are placed in `SavedNotes/` beside `app.py`. You can open this folder in Windows File Explorer or macOS Finder and back it up. Notes are plain JSON files; do not commit private notes to a public repository.

## Project structure
```text
AirType-Studio/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── FULL_BUILD_PROMPT.txt
├── GITHUB_REPOSITORY_INFO.txt
├── templates/
└── static/
```

## Privacy and security
- Flask binds to `127.0.0.1` by default; this is intended for local use.
- Camera permission is requested only when you enable the camera.
- Video is processed in the browser and is not sent to the Flask server.
- Notes are plain files and can be read by anyone with access to your computer.
- Do not expose this development server publicly without authentication, CSRF protection, deployment hardening, and a security review.

## Troubleshooting
- **Camera unavailable:** use localhost or HTTPS, check browser permissions, and close other apps using the camera.
- **Gesture model fails to load:** check your internet connection; MediaPipe is loaded from a CDN.
- **Notes won't save:** ensure `python app.py` is running and the project folder is writable.

## Tech stack
Python, Flask, HTML, CSS, vanilla JavaScript, MediaPipe Hands, and JSON file storage.

## License
MIT. See [LICENSE](LICENSE).
