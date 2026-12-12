# 🔐 Face Authentication System

A real-time **AI-Based Face Authentication System** built using **Python, OpenCV, YuNet, and SFace**.

This project uses a webcam to detect and recognize faces in real time. It compares the detected face with a locally registered reference image using deep-learning-based facial feature extraction.

If the detected face matches the registered reference face, the system displays **Verified Access**. Otherwise, it displays **Unauthorized Access**.

The application uses OpenCV's YuNet model for face detection and SFace for face recognition, without requiring the `dlib` or `face_recognition` libraries.

---

## 🚀 Features

- 🎥 Real-time webcam-based face detection
- 👤 Face detection using the YuNet deep-learning model
- 🧠 Face recognition using the SFace model
- 🔐 Real-time identity verification
- ✅ Verified Access detection
- ❌ Unauthorized Access detection
- 👥 Multiple-face detection and warning
- 🖼️ Reference face registration using an image
- 📊 Facial similarity score display
- ⚡ Real-time FPS counter
- 🟢 Green bounding box for verified faces
- 🔴 Red bounding box for unauthorized faces
- 🟠 Multiple-face warning
- ❎ Exit using the window close button (X)
- ⌨️ Keyboard controls using Q and ESC
- 💻 Lightweight OpenCV-based implementation

---

## 🛠️ Technologies & Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| YuNet | Real-time face detection |
| SFace | Facial feature extraction and recognition |
| ONNX | Pre-trained AI model format |
| NumPy | Numerical and array operations |

### AI Models

| Model | Purpose |
|---|---|
| YuNet | Detects faces and facial landmarks |
| SFace | Extracts facial features and compares faces |

Both models are obtained from the [OpenCV Zoo](https://github.com/opencv/opencv_zoo).

---

## 📋 Requirements

Before running the project, make sure your system has:

- Python 3.12 recommended
- Working webcam
- Internet connection for downloading dependencies and models
- Git
- Windows, Linux, or macOS (camera compatibility may vary)

**Tested development environment:**
- Python 3.12.7
- OpenCV 5.1.0
- NumPy 2.5.5
- Windows 11

**Note:** This implementation does not require `dlib` or `face_recognition`. It uses OpenCV's YuNet and SFace models instead.

---

## 📁 Project Structure

```text
Face-Authentication-System/
│
├── face_authentication.py
├── requirements.txt
├── README.md
│
└── screenshots/
    └── face-authentication-demo.png
```

**Privacy Note:** `sumit.jpg` is a local reference image. 

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/Sumitkumar136/Face-Authentication-System.git
```

Move into the project directory:

```bash
cd Face-Authentication-System
```

## 2. Create a Virtual Environment

A virtual environment is recommended to avoid dependency conflicts.

### Windows PowerShell

```powershell
py -3.12 -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

---

## 📦 requirements.txt

The project uses the following dependencies:

```text
opencv-contrib-python>=4.8.0
numpy>=1.23
```

**Important:** Do not install `opencv-python` and `opencv-contrib-python` together in the same environment. This project uses `opencv-contrib-python`.

---

## 4. Download the Pre-trained AI Models

The project requires two ONNX model files.

### YuNet – Face Detection

File name:

```text
face_detection_yunet_2023mar.onnx
```

Download:

[Download YuNet Model](https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx)

### SFace – Face Recognition

File name:

```text
face_recognition_sface_2021dec.onnx
```

Download:

[Download SFace Model](https://github.com/opencv/opencv_zoo/raw/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx)

Place both downloaded model files in the main project directory, alongside `face_authentication.py`.

Refer to the upstream model licenses before redistributing the model files:
- [YuNet Model License](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet)
- [SFace Model License](https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface)

---

## 📷 Add Your Reference Face

The application requires a reference image of the person who should be authenticated.

Place your reference image in the same directory as the Python file.

Rename it to:

```text
sumit.jpg
```

Example:

```text
Face-Authentication-System/
│
├── face_authentication.py
├── sumit.jpg
└── ...
```

### Reference Image Guidelines

- Use a clear front-facing face image.
- Ensure good lighting.
- Prefer an image containing only one face.
- Avoid heavy face obstruction.
- Use a reasonably high-resolution image.

**Privacy:** Keep your personal reference image locally. Do not commit it to a public GitHub repository.

---

# ▶️ Run the Project

After installing dependencies and downloading the required models, execute:

```bash
python face_authentication.py
```

The application will:

1. Load the YuNet and SFace models.
2. Load and register the reference face from `sumit.jpg`.
3. Initialize the webcam.
4. Capture live video frames.
5. Detect faces in each frame.
6. Extract facial features using SFace.
7. Compare the detected face with the registered reference face.
8. Display the authentication result.

---

# 🔐 Authentication Workflow

```text
             Reference Face Image
                      |
                      v
               Load Reference
                      |
                      v
              YuNet Face Detection
                      |
                      v
               Face Alignment
                      |
                      v
             SFace Feature Extraction
                      |
                      v
              Register Face Features
                      |
                      v
                Start Webcam
                      |
                      v
               Capture Frame
                      |
                      v
              YuNet Face Detection
                      |
                      v
               Face Alignment
                      |
                      v
             SFace Feature Extraction
                      |
                      v
              Cosine Similarity
                      |
                      v
                Face Match?
                 /       \
               YES        NO
                |          |
                v          v
          Verified     Unauthorized
           Access        Access
```

---

# 🧠 How Face Recognition Works

The system does not compare two images pixel by pixel.

Instead, it uses deep-learning-based facial feature extraction.

### 1. Face Detection – YuNet

YuNet detects faces in the reference image and live webcam frames.

It also provides facial landmarks that help align the detected face.

### 2. Face Alignment

The detected face is aligned and cropped before recognition.

This helps prepare the face image for feature extraction.

### 3. Feature Extraction – SFace

SFace converts the aligned face into a numerical feature representation.

### 4. Face Matching

The system compares the reference features with the webcam face features using cosine similarity.

### 5. Authentication Result

The similarity score is compared against a configured threshold to determine whether the face matches.

---

# ⚙️ Face Matching Threshold

The project currently uses:

```python
THRESHOLD = 0.363
```

The comparison is performed using OpenCV's cosine similarity:

```python
score = recognizer.match(
    known_features,
    features,
    cv2.FaceRecognizerSF_FR_COSINE
)
```

Authentication condition:

```python
if score >= THRESHOLD:
    status = "Verified Access"
else:
    status = "Unauthorized Access"
```

A higher cosine similarity score indicates a closer match.

The threshold may need adjustment depending on:

- Camera quality
- Lighting conditions
- Face angle
- Image quality
- Distance from the webcam

**Note:** The threshold is an initial configuration, not a guaranteed security boundary. It should be evaluated using genuine and non-matching faces before real-world use.

---

# 🖥️ Application Output

### Verified Access

When the detected face matches the registered reference face:

```text
Verified Access
Similarity: 0.67
```

The application displays a green bounding box.

### Unauthorized Access

When the detected face does not match:

```text
Unauthorized Access
Similarity: 0.20
```

The application displays a red bounding box.

### Multiple Faces Detected

When more than one face appears in the frame:

```text
Multiple Faces Detected
```

The application displays a warning instead of authenticating multiple faces.

### No Face Detected

When no face is visible:

```text
No Face Detected
```

---

# 📊 Real-Time Performance Information

The application displays an FPS counter.

FPS (Frames Per Second) represents how many frames are processed per second.

It provides a basic indication of real-time processing performance.

---

# 🎥 Webcam Configuration

The application uses OpenCV to access the webcam.

Default camera:

```python
camera = cv2.VideoCapture(0)
```

If the default camera does not work, another camera index may be tested.

For Windows, DirectShow can also be tried:

```python
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
```

The correct camera index and backend depend on the connected camera and system configuration.

---

# ⌨️ Controls

| Key / Action | Function |
|---|---|
| `Q` | Exit application |
| `ESC` | Exit application |
| Window X button | Close application |

The application releases the webcam and closes OpenCV windows when exiting.

---

# 🧪 Testing

## 1. Authorized User

Use the same person's face that is registered in `sumit.jpg`.

Expected result:

```text
Verified Access
```

## 2. Unauthorized User

Use another person's face in front of the webcam.

Expected result:

```text
Unauthorized Access
```

## 3. Multiple Faces

Place multiple faces in front of the webcam.

Expected result:

```text
Multiple Faces Detected
```

## 4. No Face

Move away from the camera.

Expected result:

```text
No Face Detected
```

---

# ⚠️ Troubleshooting

## 1. Model File Not Found

If you see:

```text
FileNotFoundError: File not found
```

Check that both ONNX model files are present in the project directory with the correct filenames.

## 2. Reference Image Not Found

If you see:

```text
FileNotFoundError: sumit.jpg
```

Make sure the reference image is present in the main project directory.

## 3. No Face Detected in Reference Image

Use a clear, front-facing image with good lighting and only one visible face.

## 4. OpenCV Import Error

Test OpenCV:

```bash
python -c "import cv2; print(cv2.__version__)"
```

If OpenCV is missing:

```bash
python -m pip install opencv-contrib-python
```

## 5. Webcam Does Not Open

Check that:

- The webcam is connected.
- No other application is using the camera.
- Camera permissions are enabled.
- The correct camera index is selected.

For Windows, try:

```python
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
```

You can also test another camera index:

```python
camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)
```

## 6. Webcam Frame Read Error

If the application displays:

```text
Unable to read webcam frame.
```

Close other camera applications and check Windows camera permissions.

Try the DirectShow backend if the default Windows camera backend fails.

---

# 🔒 Privacy & Security

This project is developed primarily for educational and demonstration purposes.

Facial recognition involves biometric information and should be used responsibly.

Important considerations:

- Obtain appropriate consent before processing facial images.
- Do not publicly upload private reference images.
- Avoid storing biometric information unnecessarily.
- Protect any stored facial features and authentication records.
- Consider liveness detection and anti-spoofing mechanisms.

**Important:** Basic face matching alone is not sufficient for high-security authentication. This project does not currently implement liveness detection or anti-spoofing protection.

---

# 🚀 Future Improvements

The project can be extended with:

- Multiple registered users
- User registration and enrollment
- Database integration
- Login and logout system
- Liveness detection
- Anti-spoofing protection
- Attendance management
- Authentication history
- Access logs
- Authentication timestamps
- Email notifications
- Admin dashboard
- User management
- Secure biometric data storage
- Improved graphical user interface
- Cloud deployment
- Mobile application integration

---

# 🎯 Possible Use Cases

- 🏫 Smart attendance systems
- 💻 Computer login authentication
- 🏢 Office access control
- 🔬 Laboratory access control
- 🏠 Personal security demonstrations
- 🎓 Educational computer vision projects
- 🔐 Identity verification prototypes

---

# 📚 Learning Outcomes

Through this project, I explored and practiced:

- Python programming
- Computer Vision
- Face Detection
- Face Recognition
- YuNet face detection
- SFace feature extraction
- OpenCV
- ONNX models
- Cosine Similarity
- Real-Time Image Processing
- Webcam Video Processing
- Authentication Logic
- Python Virtual Environments
- Dependency Management
- Error Handling

---

# 📸 Demo

Add a screenshot of the running application inside the `screenshots` folder.

Example:

```text
screenshots/
└── face-authentication-demo.png
```

Display it in the README:

```markdown
## 📸 Project Demo

[![Face Authentication Demo](screenshots/face-authentication-demo.png)](https://github.com/Sumitkumar136/Face-Authentication-System/blob/main/screenshots/face-authentication-demo.png?raw=true)
```

---

# 🔧 Development Environment

| Component | Technology |
|---|---|
| Programming Language | Python 3.12.7 |
| Computer Vision | OpenCV 5.1.0 |
| Face Detection | YuNet |
| Face Recognition | SFace |
| Model Format | ONNX |
| Numerical Computing | NumPy |
| Operating System | Windows 11 |

---

# ⭐ Project Highlights

```text
Python
   +
OpenCV
   +
YuNet
   +
SFace
   +
Deep Learning
   +
Computer Vision
   =
Real-Time Face Authentication System
```

---

# 👨‍💻 Author

## Sumit Kumar

**MCA – Artificial Intelligence & Machine Learning**

### Areas of Interest

- Artificial Intelligence
- Machine Learning
- Computer Vision
- Python Development
- Software Development

---

# ⭐ Support

If you found this project useful or interesting, consider giving the repository a ⭐ star.

Your feedback and suggestions are always welcome.

---

# 📜 License

This project is created for educational and demonstration purposes.

Please refer to the respective licenses of third-party models used in this project.
