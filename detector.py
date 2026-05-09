import cv2

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    'haarcascade_frontalface_default.xml'
)

# Start webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Initial trust score
score = 100

# Violation counters
no_face_count = 0
multiple_face_count = 0

while True:

    # Read webcam frame
    ret, frame = cap.read()

    # Check webcam access
    if not ret:
        print("Cannot access webcam")
        break

    # Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    # No face detected
    if len(faces) == 0:

        print("WARNING: Face Not Detected")

        score -= 1
        no_face_count += 1

    # Multiple faces detected
    if len(faces) > 1:

        print("WARNING: Multiple Faces Detected")

        score -= 2
        multiple_face_count += 1

    # Prevent negative score
    if score < 0:
        score = 0

    # Draw rectangle around faces
    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            2
        )

    # Display trust score
    cv2.putText(
        frame,
        f"Trust Score: {score}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Show webcam window
    cv2.imshow("AI Exam Guardian", frame)

    # Press ESC to exit
    if cv2.waitKey(1) == 27:
        break

# Generate report
with open("report.txt", "w") as file:

    file.write("AI ONLINE EXAM GUARDIAN REPORT\n")
    file.write("---------------------------------\n")
    file.write(f"Final Trust Score: {score}\n")
    file.write(f"No Face Violations: {no_face_count}\n")
    file.write(f"Multiple Face Violations: {multiple_face_count}\n")

# Release webcam
cap.release()
cv2.destroyAllWindows()

print("Report Generated Successfully")