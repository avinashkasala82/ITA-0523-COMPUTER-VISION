import cv2

# Read captured video
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not opened")
    exit()

print("Press Q to stop recording")

# Capture and save video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')

out = cv2.VideoWriter(
    "captured_video.mp4",
    fourcc,
    20.0,
    (640, 480)
)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))

    cv2.imshow("Video Recording", frame)

    out.write(frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()


# Read recorded video
video = cv2.VideoCapture("captured_video.mp4")

print("Playing Slow Motion Video")

# Slow motion
while True:

    ret, frame = video.read()

    if not ret:
        break

    cv2.imshow("Slow Motion", frame)

    if cv2.waitKey(100) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()


# Read video again
video = cv2.VideoCapture("captured_video.mp4")

print("Playing Fast Motion Video")

# Fast motion
while True:

    ret, frame = video.read()

    if not ret:
        break

    cv2.imshow("Fast Motion", frame)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()