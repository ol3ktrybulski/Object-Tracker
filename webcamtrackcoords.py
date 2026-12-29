
import cv2
import numpy as np

# Start webcam
camera = cv2.VideoCapture(0)

# Minimum object area to ignore noise
MIN_AREA = 500

while True:

    success, frame = camera.read()

    if not success:
        break

    # Get camera resolution
    height, width = frame.shape[:2]

    # Convert to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Red colour ranges
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])

    # Create red mask
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = cv2.bitwise_or(mask1, mask2)

    # Remove small noise
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(
        mask, cv2.MORPH_OPEN, kernel
    )
    mask = cv2.morphologyEx(
        mask, cv2.MORPH_CLOSE, kernel
    )

    # Find contours (individual red objects)
    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Find biggest red object
    if contours:

        biggest = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(biggest)

        if area > MIN_AREA:

            # Get bounding rectangle
            x, y, w, h = cv2.boundingRect(biggest)

            # Calculate centre coordinates
            cx = x + w // 2
            cy = y + h // 2

            # Normalise coordinates (0-1000)
            norm_x = int((cx / width) * 1000)
            norm_y = int((cy / height) * 1000)

            # Draw tracking rectangle
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            # Draw centre point
            cv2.circle(
                frame,
                (cx, cy),
                8,
                (255, 0, 0),
                -1
            )

            # Display coordinates
            cv2.putText(
                frame,
                f"X: {cx} Y: {cy}",
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Send coordinates to terminal
            print(
                f"X:{norm_x},Y:{norm_y}",
                flush=True
            )

    # Display windows
    cv2.imshow("Object Tracking", frame)
    cv2.imshow("Red Detection", mask)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
