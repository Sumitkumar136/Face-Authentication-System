# 🔐 Face Authentication System

A real-time **Face Authentication System** built using **Python, OpenCV, and face_recognition**.

This project uses a webcam to detect faces in real time, generate facial encodings, and compare them with a registered reference face. If the detected face matches the registered face, the system displays **"Verified Access"**. Otherwise, it displays **"Unauthorized Access"**.

---

## 🚀 Features

* 🎥 Real-time webcam-based face detection
* 👤 Face recognition using facial encodings
* 🔐 Real-time identity authentication
* ✅ Verified Access detection
* ❌ Unauthorized Access detection
* 👥 Multiple face detection support
* 🖼️ Reference face registration using an image
* ⚙️ Configurable face recognition tolerance
* 💻 Simple Python-based implementation
* ⚡ Real-time image processing using OpenCV
* 🧠 Machine-learning-based facial recognition

---

## 🛠️ Technologies & Libraries

| Technology / Library    | Purpose                                            |
| ----------------------- | -------------------------------------------------- |
| Python                  | Core programming language                          |
| OpenCV                  | Webcam access and real-time image processing       |
| face_recognition        | Face detection, face encoding, and face comparison |
| dlib                    | Machine-learning backend used by face recognition  |
| NumPy                   | Numerical and array operations                     |
| Pillow                  | Image loading and processing                       |
| face_recognition_models | Pre-trained face recognition model files           |

---

## 📋 Requirements

Before running this project, make sure your system has:

* Python 3.10 / 3.11 / 3.12
* Working webcam
* Internet connection for installing dependencies
* Git
* Windows, Linux, or macOS

> **Note:** The `face_recognition` library depends on `dlib` and pre-trained face recognition models. Installation can sometimes require additional configuration, especially on Windows.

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

> **Privacy Note:** The reference face image should not be uploaded to a public repository if it contains personal biometric information. Users should provide their own reference image locally.

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

Clone the repository using Git:

```bash
git clone https://github.com/Sumitkumar136/Face-Authentication-System.git
```

Move into the project directory:

```bash
cd Face-Authentication-System
```

---

## 2. Create a Virtual Environment

It is recommended to use a virtual environment so that project dependencies do not conflict with other Python projects.

### Windows

Create the virtual environment:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### macOS / Linux

Create the virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

---

# 📦 Install Dependencies

First, upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install a compatible version of `setuptools`:

```bash
python -m pip install "setuptools<81"
```

Install OpenCV:

```bash
python -m pip install opencv-python
```

Install face recognition:

```bash
python -m pip install face-recognition
```

Install NumPy:

```bash
python -m pip install numpy
```

Install Pillow:

```bash
python -m pip install Pillow
```

Install the required face recognition models:

```bash
python -m pip install git+https://github.com/ageitgey/face_recognition_models.git
```

---

# 📄 Install Dependencies Using requirements.txt

You can install the main project dependencies using:

```bash
python -m pip install -r requirements.txt
```

After that, install the face recognition models:

```bash
python -m pip install git+https://github.com/ageitgey/face_recognition_models.git
```

---

## 📝 requirements.txt

The `requirements.txt` file should contain:

```text
opencv-python
face-recognition
numpy
Pillow
setuptools<81
```

> **Note:** `face_recognition_models` is installed separately because it is distributed through its GitHub repository and provides the required pre-trained model files.

---

# 📷 Add Your Reference Face

The application requires a reference image of the person who should be authenticated.

Place the reference image in the same folder as the Python file.

For example:

```text
Face-Authentication-System/
│
├── face_authentication.py
├── sumit.jpg
└── ...
```

The reference image should:

* Clearly show the person's face
* Have good lighting
* Ideally contain only one face
* Have reasonable image quality
* Avoid extreme angles
* Avoid heavy face obstruction

> **Privacy:** Do not upload your personal face image to a public GitHub repository. Keep it locally and add it to `.gitignore`.

---

# ▶️ Run the Project

After installing all dependencies and adding the reference image, run:

```bash
python face_authentication.py
```

The webcam will open automatically.

The system will continuously capture frames from the webcam, detect faces, and compare them with the registered reference face.

---

# 🔐 Authentication Workflow

The application follows this process:

```text
                  Reference Image
                         │
                         ▼
                    Load Image
                         │
                         ▼
              Generate Face Encoding
                         │
                         ▼
                   Start Webcam
                         │
                         ▼
                  Capture Frame
                         │
                         ▼
                   Detect Faces
                         │
                         ▼
              Generate Face Encoding
                         │
                         ▼
             Compare Face Encoding
                         │
                         ▼
                  ┌─────────────┐
                  │ Face Match? │
                  └──────┬──────┘
                         │
                 ┌───────┴───────┐
                 │               │
                YES              NO
                 │               │
                 ▼               ▼
          Verified Access   Unauthorized Access
```

---

# 🧠 How Face Recognition Works

The system does not simply compare two images pixel by pixel.

Instead, the `face_recognition` library converts a detected face into a numerical representation called a **face encoding**.

The general process is:

```text
Face Image
    │
    ▼
Face Detection
    │
    ▼
Face Encoding
    │
    ▼
Numerical Face Representation
    │
    ▼
Compare With Registered Encoding
    │
    ▼
Authentication Result
```

The generated face encoding represents important facial characteristics.

The system then compares the webcam face encoding with the encoding generated from the registered reference image.

---

# ⚙️ Face Recognition Tolerance

The project currently uses:

```python
tolerance=0.45
```

The comparison is performed using:

```python
matches = face_recognition.compare_faces(
    [known_encoding],
    face_encoding,
    tolerance=0.45
)
```

A lower tolerance generally results in stricter matching, while a higher tolerance allows more variation.

For example:

```python
tolerance=0.5
```

or:

```python
tolerance=0.6
```

The appropriate value depends on:

* Camera quality
* Lighting conditions
* Face angle
* Image quality
* Distance from camera
* Required authentication strictness

---

# 🖥️ Output

When the detected face matches the registered face:

```text
Verified Access
```

When the detected face does not match:

```text
Unauthorized Access
```

The authentication status is displayed directly on the webcam window.

---

# 🎥 Webcam

The project uses OpenCV to access the webcam:

```python
video_capture = cv2.VideoCapture(0)
```

If the default camera does not work, another camera index can be tested:

```python
video_capture = cv2.VideoCapture(1)
```

The correct camera index depends on the cameras connected to the system.

---

# ⌨️ Controls

| Key | Action               |
| --- | -------------------- |
| `Q` | Exit the application |

Press **Q** to close the webcam window and stop the application.

---

# 🧪 Testing

## Authorized User

Use the same person whose face is stored in the reference image.

Expected result:

```text
Verified Access
```

---

## Unauthorized User

Use another person's face in front of the webcam.

Expected result:

```text
Unauthorized Access
```

---

## Multiple Faces

The application can detect multiple faces appearing in the webcam frame.

Each detected face is processed and compared with the registered face encoding.

---

# ⚠️ Troubleshooting

## 1. `face_recognition_models` Error

If you see:

```text
Please install `face_recognition_models` with this command before using `face_recognition`
```

install the required models:

```bash
python -m pip install git+https://github.com/ageitgey/face_recognition_models.git
```

---

## 2. `pkg_resources` Error

If you see:

```text
ModuleNotFoundError: No module named 'pkg_resources'
```

install a compatible version of setuptools:

```bash
python -m pip install "setuptools<81"
```

Then test:

```bash
python -c "import pkg_resources; print('pkg_resources OK')"
```

Expected output:

```text
pkg_resources OK
```

---

## 3. `face_recognition` Import Error

Test the installation:

```bash
python -c "import face_recognition; print('face_recognition OK')"
```

Expected output:

```text
face_recognition OK
```

---

## 4. `sumit.jpg` Not Found

If you see:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'sumit.jpg'
```

make sure the reference image is located in the correct directory.

Example:

```text
Face-Authentication-System/
│
├── face_authentication.py
└── sumit.jpg
```

---

## 5. No Face Detected in Reference Image

If the reference image does not contain a clearly detectable face, face encoding cannot be generated.

Use a clear image with:

* Good lighting
* Front-facing face
* One visible person
* Reasonable image resolution

---

## 6. Webcam Does Not Open

Make sure:

* Your webcam is connected
* No other application is using the webcam
* Camera permissions are enabled
* The correct camera index is being used

Try:

```python
video_capture = cv2.VideoCapture(0)
```

If required, try:

```python
video_capture = cv2.VideoCapture(1)
```

---

# 🔒 Privacy & Security

This project is developed primarily for educational and demonstration purposes.

Facial recognition involves biometric information and should be used responsibly.

Do not upload private facial images or biometric information to a public repository without appropriate consent.

For a production-level authentication system, additional security mechanisms should be implemented, such as:

* Secure biometric data storage
* Encryption
* User access policies
* Liveness detection
* Anti-spoofing mechanisms
* Authentication logs
* Secure database management
* Privacy controls
* Proper user consent

> **Important:** A basic face-recognition system should not be considered sufficient by itself for high-security authentication.

---

# 🚀 Future Improvements

The project can be extended with:

* [ ] Multiple registered users
* [ ] User registration system
* [ ] Database integration
* [ ] Login and logout system
* [ ] Liveness detection
* [ ] Anti-spoofing protection
* [ ] Attendance management
* [ ] Authentication history
* [ ] Access logs
* [ ] Authentication timestamps
* [ ] Email notifications
* [ ] Admin dashboard
* [ ] User management
* [ ] Secure biometric data storage
* [ ] Improved graphical user interface
* [ ] Cloud deployment
* [ ] Mobile application integration

---

# 🎯 Possible Use Cases

This project can be extended for:

* 🏫 Smart attendance systems
* 💻 Computer login authentication
* 🏢 Office access control
* 🔬 Laboratory access control
* 🏠 Personal security systems
* 👥 Visitor identification
* 🎓 Educational computer vision projects
* 🔐 Identity verification systems

---

# 📚 Learning Outcomes

Through this project, I explored and practiced:

* Python programming
* Computer Vision
* Face Detection
* Face Recognition
* Facial Encodings
* OpenCV
* Webcam Video Processing
* Machine Learning Models
* Real-Time Image Processing
* Image Processing
* Python Package Management
* Authentication Logic
* Model-based comparison
* Error handling and troubleshooting

---

# 📸 Demo

Add a screenshot of the running application inside the `screenshots` folder.

Example:

```text
screenshots/
└── face-authentication-demo.png
```

Then display it in this README:

```markdown
![Face Authentication Demo](screenshots/face-authentication-demo.png)
```

---

# 📂 Recommended Repository Structure

```text
Face-Authentication-System/
│
├── face_authentication.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    └── face-authentication-demo.png
```

Keep personal reference images such as `sumit.jpg` outside the public repository or add them to `.gitignore`.

---

# 🔧 Development Environment

The project was developed and tested using:

| Component            | Technology       |
| -------------------- | ---------------- |
| Programming Language | Python           |
| Computer Vision      | OpenCV           |
| Face Recognition     | face_recognition |
| Model Backend        | dlib             |
| Image Processing     | Pillow           |
| Numerical Computing  | NumPy            |

---

# ⭐ Project Highlights

This project demonstrates the practical implementation of:

```text
Python
   +
OpenCV
   +
Computer Vision
   +
Face Recognition
   +
Machine Learning Models
   =
Real-Time Face Authentication
```

---

# 👨‍💻 Author

## Sumit Kumar

**MCA – Artificial Intelligence & Machine Learning**

### Areas of Interest

* Artificial Intelligence
* Machine Learning
* Computer Vision
* Python Development
* Software Development

---

# ⭐ Support

If you found this project useful or interesting, consider giving the repository a ⭐ star.

Your feedback and suggestions are always welcome.

---

# 📜 License

This project is created for educational and demonstration purposes.

You are free to use and modify the code for learning and personal projects.
