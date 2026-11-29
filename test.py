
import cv2

from lane_detection import detect_lanes
from risk_detection import analyze_risk


video = cv2.VideoCapture("videos/road.mp4")

if not video.isOpened():
    print("ERROR: Cannot open road.mp4")
    exit()

print("RoadGuard AI started!")
print("Video opened successfully!")

window_name = "RoadGuard AI - Risk Detection"

cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 900, 500)

while True:

    success, frame = video.read()

    if not success:
        break

    height, width = frame.shape[:2]

    # Module 1: Detect road lanes
    result, lanes = detect_lanes(frame)

    # Module 2: Analyze potential risks
    message, risk = analyze_risk(lanes, width)

    # Select warning color
    if risk == "HIGH":
        color = (0, 0, 255)

    elif risk == "MEDIUM":
        color = (0, 165, 255)

    elif risk == "LOW":
        color = (0, 255, 0)

    else:
        color = (180, 180, 180)


    # Create a large warning banner
    cv2.rectangle(
        result,
        (10, 10),
        (width - 10, 100),
        (30, 30, 30),
        -1
    )

    # Display a larger risk message
    cv2.putText(
        result,
        message,
        (30, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        color,
        4,
        cv2.LINE_AA
    )

    cv2.imshow(window_name, result)

    # Press Q to quit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()

print("RoadGuard AI analysis finished!")
