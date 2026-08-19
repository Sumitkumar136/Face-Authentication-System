import cv2
import face_recognition

# Load your reference image
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(BASE_DIR, "sumit.jpg")

known_image = face_recognition.load_image_file(image_path)
known_encoding = face_recognition.face_encodings(known_image)[0]

# Start webcam
video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    access_status = "Unauthorized Access"

    for face_encoding in face_encodings:
        # Strict comparison (tolerance 0.45)
        matches = face_recognition.compare_faces([known_encoding], face_encoding, tolerance=0.45)
        if True in matches:
            access_status = "Verified Access"
        else:
            access_status = "Unauthorized Access"

    # Show status on frame
    cv2.putText(frame, access_status, (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0) if access_status == "Verified Access" else (0, 0, 255), 2)

    cv2.imshow('Face Authentication', frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
