
import cv2
import numpy as np

# Store previous lane positions between frames
previous_lanes = {
    "left": None,
    "right": None
}

SMOOTHING_FACTOR = 0.25


def smooth_lane(current_lane, previous_lane):

    if current_lane is None:
        return previous_lane

    if previous_lane is None:
        return current_lane

    smoothed = (
        SMOOTHING_FACTOR * np.array(current_lane, dtype=float)
        + (1 - SMOOTHING_FACTOR) * np.array(previous_lane, dtype=float)
    )

    # Keep decimal values; do NOT convert slope to integer
    return tuple(smoothed)

def detect_lanes(frame):

    height, width = frame.shape[:2]

    # 1. Convert image to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 2. Reduce noise
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # 3. Detect edges
    edges = cv2.Canny(blur, 50, 150)

    # 4. Define the road region
    mask = np.zeros_like(edges)

    polygon = np.array([[
        (int(width * 0.05), height),
        (int(width * 0.40), int(height * 0.55)),
        (int(width * 0.60), int(height * 0.55)),
        (int(width * 0.95), height)
    ]], dtype=np.int32)

    cv2.fillPoly(mask, polygon, 255)

    road_edges = cv2.bitwise_and(edges, mask)

    # 5. Detect line segments
    lines = cv2.HoughLinesP(
        road_edges,
        1,
        np.pi / 180,
        30,
        minLineLength=30,
        maxLineGap=100
    )

    left_lines = []
    right_lines = []

    y_bottom = height - 1
    y_top = int(height * 0.60)

    if lines is not None:

        lines = np.array(lines).reshape(-1, 4)

        for line in lines:

            x1, y1, x2, y2 = map(int, line)

            if x2 == x1:
                continue

            # Calculate slope
            slope = (y2 - y1) / (x2 - x1)

            # Reject horizontal and extremely steep lines
            if abs(slope) < 0.35 or abs(slope) > 3.0:
                continue

            intercept = y1 - slope * x1

            # Estimate line positions
            x_bottom = (y_bottom - intercept) / slope
            x_top = (y_top - intercept) / slope

            length = np.sqrt(
                (x2 - x1) ** 2 + (y2 - y1) ** 2
            )

            # 6. Filter left and right lane candidates
            if slope < 0:

                if width * 0.05 < x_bottom < width * 0.60:
                    left_lines.append(
                        (slope, intercept, length)
                    )

            else:

                if width * 0.40 < x_bottom < width * 0.95:
                    right_lines.append(
                        (slope, intercept, length)
                    )

    # 7. Calculate weighted average of lines
    def average_line(group):

        if not group:
            return None

        weights = np.array([item[2] for item in group])
        slopes = np.array([item[0] for item in group])
        intercepts = np.array([item[1] for item in group])

        slope = np.average(slopes, weights=weights)
        intercept = np.average(intercepts, weights=weights)

        return slope, intercept

    left = average_line(left_lines)
    right = average_line(right_lines)
    # Smooth lane positions between frames
    global previous_lanes

    left = smooth_lane(
        left,
        previous_lanes["left"]
    )

    right = smooth_lane(
        right,
        previous_lanes["right"]
    )

    previous_lanes["left"] = left
    previous_lanes["right"] = right

    # 8. Draw lane boundaries
    lane_overlay = np.zeros_like(frame)

    detected = []

    for line in [left, right]:

        if line is None:
            detected.append(None)
            continue

        slope, intercept = line

        # Avoid division by zero or invalid values
        if not np.isfinite(slope) or abs(slope) < 0.001:
            detected.append(None)
            continue

        x_bottom_value = (y_bottom - intercept) / slope
        x_top_value = (y_top - intercept) / slope

        if not np.isfinite(x_bottom_value) or not np.isfinite(x_top_value):
            detected.append(None)
            continue

        x_bottom = int(x_bottom_value)
        x_top = int(x_top_value)

        # Make sure coordinates stay inside the image
        x_bottom = max(0, min(width - 1, x_bottom))
        x_top = max(0, min(width - 1, x_top))

        cv2.line(
            lane_overlay,
            (x_bottom, y_bottom),
            (x_top, y_top),
            (0, 255, 0),
            8
        )

        detected.append((x_bottom, x_top))

    # 9. Combine original frame and lane overlay
    result = cv2.addWeighted(
        frame,
        0.85,
        lane_overlay,
        1.0,
        0
    )

    return result, detected
