
import cv2
import numpy as np

camera = cv2.VideoCapture(1)
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERROR: Cannot connect to webcam!")
    exit()
else:
    print("Webcam connected successfully!")

while True:
    success, frame = camera.read()

    if not success:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define red colour ranges
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])

    # Detect red pixels
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = cv2.bitwise_or(mask1, mask2)

    # Find contours (red objects)
    contours, hierarchy = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    # Display original frame
    display = frame.copy()

    for contour in contours:

        # Ignore tiny red areas
        if cv2.contourArea(contour) < 500:
            continue

        # Get bounding rectangle
        x, y, w, h = cv2.boundingRect(contour)

        # Calculate centre coordinates
        cx = x + w // 2
        cy = y + h // 2

        # Draw rectangle around object
        cv2.rectangle(display, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # Display coordinates
        cv2.putText(
            display,
            f"X: {cx}, Y: {cy}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        # Draw centre point
        cv2.circle(display, (cx, cy), 5, (255, 255, 255), -1)

    # Display windows
    cv2.imshow("Webcam - Object Coordinates", display)
    cv2.imshow("Red Detection", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
