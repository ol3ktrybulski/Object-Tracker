Webcam Object Tracking Project

What is this project?

I'm working on building a camera that can automatically detect and follow objects.

The idea is fairly simple: use a normal webcam to find a red object, work out where it is on the screen, and eventually use that information to control motors that physically move the camera to follow it.

I'm using Python and OpenCV for the camera and object detection, with the plan to connect everything to an Arduino and a couple of servo motors.

This is a project I'm building step by step to learn more about programming, computer vision, electronics and robotics.

My Thinking

I wanted to build something that could actually see an object and react to its movement.

Instead of trying to build the entire system at once, I decided to break it down into smaller problems.

The first problem is getting the computer to recognise an object. I chose red because it's relatively straightforward to separate from other colours using image processing.

Once the computer can recognise something red, the next challenge is figuring out exactly where it is.

From there, I can turn its position into coordinates and send those coordinates to an Arduino. The Arduino will eventually use them to control the motors.

The overall idea is:

Detect something → Find its position → Send the position → Move the camera.

What I've built so far

At the moment, I've got a Python program that:

- Connects to a webcam and displays a live video feed.
- Looks for red objects in the camera's view.
- Finds the biggest red object if there are multiple.
- Draws a box around the object so I can see what it's tracking.
- Calculates the centre of the object.
- Continuously outputs its X and Y coordinates.

I'm using OpenCV to process the camera footage and NumPy to handle the colour ranges.

How the coordinates work

The program calculates where the object is on the screen and converts its position into a scale from 0 to 1000.

For example:

- X = 0 means the object is on the far left.
- X = 500 means it's in the middle.
- X = 1000 means it's on the far right.

The same idea applies vertically to the Y coordinate.

This means I can tell the computer exactly where the object is, rather than just knowing that it has detected something.

What I want to build next

The next step is connecting the Python program to an Arduino.

I want Python to send the object's coordinates to the Arduino through a USB connection. The Arduino will then use that information to control servo motors.

Eventually, I want to mount the webcam onto a mechanism with two servos:

- One servo to turn the camera left and right.
- One servo to tilt the camera up and down.

The goal is for the camera to automatically follow the red object and try to keep it in the centre of the screen.

Project Roadmap

- [x] Connect webcam using Python.
- [x] Detect red objects.
- [x] Find the biggest red object.
- [x] Calculate its centre coordinates.
- [x] Display the coordinates in real time.
- [ ] Connect Python to Arduino.
- [ ] Send coordinates through USB.
- [ ] Get Arduino to read and understand the coordinates.
- [ ] Connect servo motors.
- [ ] Make the camera move towards the object.
- [ ] Get the camera to continuously follow the object.

Technologies

- Python
- OpenCV
- NumPy
- Arduino (planned)
- Servo motors (planned)

Current Status

**Early development – webcam tracking is working!**

Currently focusing on getting the computer vision side working properly before moving on to the electronics and physical tracking mechanism.

I'll be documenting the progress as I build and improve the system.
