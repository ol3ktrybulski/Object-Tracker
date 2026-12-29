
import cv2

print("OpenCV version:", cv2.__version__)

for i in range(5):
    camera = cv2.VideoCapture(i)

    if camera.isOpened():
        print(f"Camera {i} CONNECTED!")

        success, frame = camera.read()

        if success:
            print("Successfully captured an image!")
            cv2.imshow("Camera Test", frame)
            cv2.waitKey(3000)
        else:
            print("Camera opened but could not capture image.")

        camera.release()
    else:
        print(f"Camera {i} NOT FOUND")

cv2.destroyAllWindows()
