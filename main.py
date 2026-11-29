
import cv2

from lane_detection import detect_lanes
from risk_detection import analyze_risk


def process_video(input_path, output_path):

    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        raise ValueError("Cannot open the input video.")

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 25

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (width, height)
    )

    if not writer.isOpened():
        cap.release()
        raise ValueError("Cannot create output video.")

    total_frames = 0
    detected_frames = 0

    risk_counts = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "UNKNOWN": 0
    }

    while True:

        success, frame = cap.read()

        if not success:
            break

        # Lane detection
        result, lanes = detect_lanes(frame)

        # Risk analysis
        message, risk = analyze_risk(lanes, width)

        # Warning colors
        if risk == "HIGH":
            color = (0, 0, 255)

        elif risk == "MEDIUM":
            color = (0, 165, 255)

        elif risk == "LOW":
            color = (0, 255, 0)

        else:
            color = (180, 180, 180)

        risk_counts[risk] += 1

        if lanes[0] is not None and lanes[1] is not None:
            detected_frames += 1

        # Warning banner
        cv2.rectangle(
            result,
            (10, 10),
            (width - 10, 110),
            (30, 30, 30),
            -1
        )

        cv2.putText(
            result,
            message,
            (30, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2,
            color,
            3,
            cv2.LINE_AA
        )

        writer.write(result)
        total_frames += 1

    cap.release()
    writer.release()

    return {
    "total_frames": total_frames,
    "detected_frames": detected_frames,
    "risk_counts": risk_counts,
    "warning_frames": (
        risk_counts["HIGH"] + risk_counts["MEDIUM"]
    )
}