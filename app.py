import subprocess
import imageio_ffmpeg
import streamlit as st
import tempfile
import os

from main import process_video


st.set_page_config(
    page_title="RoadGuard AI",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 RoadGuard AI")

st.subheader(
    "Intelligent Road Perception and Risk Detection System"
)

st.write(
    "Upload a road video to detect lane markings "
    "and analyze potential lane-boundary risks."
)

uploaded_file = st.file_uploader(
    "Choose a road video",
    type=["mp4", "avi", "mov"]
)

if uploaded_file is not None:

    st.success("Video uploaded successfully!")

    if st.button("Analyze Road Video"):

        input_path = None
        output_path = None

        try:
            # Save uploaded video temporarily
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".mp4"
            ) as input_file:

                input_file.write(uploaded_file.getvalue())
                input_path = input_file.name

            output_path = input_path + "_processed.mp4"

            with st.spinner("Analyzing video..."):
                statistics = process_video(input_path, output_path)

            # Convert the processed video to browser-compatible H.264
            h264_path = input_path + "_h264.mp4"
            ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

            subprocess.run(
                [
                    ffmpeg,
                    "-y",
                    "-i", output_path,
                    "-vcodec", "libx264",
                    "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart",
                    h264_path
                ],
                check=True,
                capture_output=True
            )

            with open(h264_path, "rb") as file:
                video_bytes = file.read()

            os.remove(h264_path)

            st.success("Analysis completed successfully!")

            st.header("Processed Road Video")

            st.video(video_bytes)
            
            st.download_button(
            label="⬇️ Download Processed Video",
            data=video_bytes,
            file_name="RoadGuard_Processed_Video.mp4",
            mime="video/mp4"

            )

            st.header("📊 Road Analysis Dashboard")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Frames",
                statistics["total_frames"]
            )

            col2.metric(
                "Detected Lane Frames",
                statistics["detected_frames"]
            )

            col3.metric(
                "Warning Frames",
                statistics["warning_frames"]
            )

            st.divider()

            st.subheader("Risk Level Distribution")

            risk_counts = statistics["risk_counts"]

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("🟢 LOW", risk_counts["LOW"])
            col2.metric("🟠 MEDIUM", risk_counts["MEDIUM"])
            col3.metric("🔴 HIGH", risk_counts["HIGH"])
            col4.metric("⚪ UNKNOWN", risk_counts["UNKNOWN"])

            st.subheader("Risk Analysis Chart")

            chart_data = {
                "Risk Level": ["LOW", "MEDIUM", "HIGH", "UNKNOWN"],
                "Number of Frames": [
                    risk_counts["LOW"],
                    risk_counts["MEDIUM"],
                    risk_counts["HIGH"],
                    risk_counts["UNKNOWN"]
                ]
            }

            st.bar_chart(
                chart_data,
                x="Risk Level",
                y="Number of Frames"
            )

            if statistics["total_frames"] > 0:

                detection_rate = (
                    statistics["detected_frames"]
                    / statistics["total_frames"]
                ) * 100

                st.metric(
                    "Lane Detection Rate",
                    f"{detection_rate:.1f}%"
                )

            st.info(
                "Risk warnings are experimental estimates based on "
                "image geometry. They are not validated driving-safety alerts."
            )


        except Exception as error:
            st.error(f"Processing error: {error}")

        finally:
            if input_path and os.path.exists(input_path):
                os.remove(input_path)

            if output_path and os.path.exists(output_path):
                os.remove(output_path)
