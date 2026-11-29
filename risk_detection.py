
def analyze_risk(detected_lanes, frame_width):

    left, right = detected_lanes

    # Check whether both lane boundaries exist
    if left is None or right is None:
        return "LANES NOT DETECTED", "UNKNOWN"

    left_x = left[0]
    right_x = right[0]

    lane_width = right_x - left_x

    if lane_width <= 0:
        return "INVALID LANE DETECTION", "UNKNOWN"

    # Estimate vehicle position using image center
    image_center = frame_width / 2

    relative_position = (
        (image_center - left_x) / lane_width
    )

    # Risk classification
    if relative_position < 0.20:
        return "HIGH RISK: LEFT BOUNDARY", "HIGH"

    elif relative_position > 0.80:
        return "HIGH RISK: RIGHT BOUNDARY", "HIGH"

    elif relative_position < 0.35:
        return "MEDIUM RISK: LEFT SIDE", "MEDIUM"

    elif relative_position > 0.65:
        return "MEDIUM RISK: RIGHT SIDE", "MEDIUM"

    else:
        return "LANE POSITION: NORMAL", "LOW"
