
import cv2
import os
import time

# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

YUNET_MODEL = os.path.join(
    BASE_DIR, "face_detection_yunet_2023mar.onnx"
)

SFACE_MODEL = os.path.join(
    BASE_DIR, "face_recognition_sface_2021dec.onnx"
)

IMAGE_PATH = os.path.join(BASE_DIR, "sumit.jpg")

WINDOW_NAME = "Face Authentication System"

THRESHOLD = 0.363

# ==========================================
# 2. CHECK REQUIRED FILES
# ==========================================

for path in [YUNET_MODEL, SFACE_MODEL, IMAGE_PATH]:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Missing file: {path}")

# ==========================================
# 3. LOAD AI MODELS
# ==========================================

detector = cv2.FaceDetectorYN_create(
    YUNET_MODEL,
    "",
    (320, 320),
    0.8,
    0.3,
    5000
)

recognizer = cv2.FaceRecognizerSF_create(
    SFACE_MODEL, ""
)

# ==========================================
# 4. REGISTER REFERENCE FACE
# ==========================================

known_image = cv2.imread(IMAGE_PATH)

if known_image is None:
    raise ValueError("Unable to load sumit.jpg")

known_height, known_width = known_image.shape[:2]

detector.setInputSize((known_width, known_height))

_, known_faces = detector.detect(known_image)

if known_faces is None or len(known_faces) == 0:
    raise ValueError("No face found in reference image!")

known_aligned = recognizer.alignCrop(
    known_image, known_faces[0]
)

known_features = recognizer.feature(known_aligned)

print("Reference face registered successfully!")

# ==========================================
# 5. START WEBCAM
# ==========================================

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("Cannot access webcam!")

cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

previous_time = time.time()

# ==========================================
# 6. MAIN AUTHENTICATION LOOP
# ==========================================

try:
    while True:

        # Detect manual window close (X button)
        try:
            if cv2.getWindowProperty(
                WINDOW_NAME,
                cv2.WND_PROP_VISIBLE
            ) < 1:
                break
        except cv2.error:
            break

        ret, frame = camera.read()

        if not ret:
            print("Unable to read webcam frame.")
            break

        height, width = frame.shape[:2]

        detector.setInputSize((width, height))

        _, faces = detector.detect(frame)

        status = "No Face Detected"
        color = (0, 255, 255)
        score = None

        # ==================================
        # 7. FACE AUTHENTICATION
        # ==================================

        if faces is not None:

            if len(faces) > 1:
                status = "Multiple Faces Detected"
                color = (0, 165, 255)

            elif len(faces) == 1:

                face = faces[0]

                aligned_face = recognizer.alignCrop(
                    frame, face
                )

                features = recognizer.feature(
                    aligned_face
                )

                score = recognizer.match(
                    known_features,
                    features,
                    cv2.FaceRecognizerSF_FR_COSINE
                )

                if score >= THRESHOLD:
                    status = "Verified Access"
                    color = (0, 255, 0)

                else:
                    status = "Unauthorized Access"
                    color = (0, 0, 255)

            # Draw bounding boxes
            for face in faces:

                x, y, w, h = face[:4].astype(int)

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    color,
                    2
                )

        # ==================================
        # 8. FPS CALCULATION
        # ==================================

        current_time = time.time()

        fps = 1 / max(
            current_time - previous_time, 0.0001
        )

        previous_time = current_time

        # ==================================
        # 9. DISPLAY INFORMATION
        # ==================================

        cv2.putText(
            frame,
            status,
            (25, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            color,
            2
        )

        if score is not None:
            cv2.putText(
                frame,
                f"Similarity: {score:.2f}",
                (25, 85),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )

        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (25, height - 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2
        )

        cv2.imshow(WINDOW_NAME, frame)

        # ==================================
        # 10. EXIT CONTROLS
        # ==================================

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q") or key == 27:
            break

finally:
    # Always release webcam and close windows
    camera.release()
    cv2.destroyAllWindows()

    print("Face Authentication System Closed.")
