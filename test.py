import cv2

camera = cv2.VideoCapture(0)

print("Camera opened:", camera.isOpened())

success, frame = camera.read()

print("Frame captured:", success)

camera.release()
