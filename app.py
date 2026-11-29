
import subprocess
import imageio_ffmpeg
import streamlit as st
import tempfile
import os

from main import process_video


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="RoadGuard AI | Road Intelligence",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM DESIGN — CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.nav-link {
    color: #B7C8D6 !important;
    text-decoration: none !important;
    font-size: 14px;
    transition: 0.2s ease;
}

.nav-link:hover {
    color: #49DCC0 !important;
}

.stApp {
    background-color: #0B1220;
    color: #E8EEF5;
}

/* Main content */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #101B2B;
    border-right: 1px solid #233247;
}

section[data-testid="stSidebar"] * {
    color: #E8EEF5;
}

/* Headings */

h1, h2, h3 {
    color: #F3F7FC !important;
    font-weight: 700 !important;
}

p {
    color: #AAB8CA;
}

/* Hero */

.hero {
    background: linear-gradient(120deg, #14283B, #123B3B);
    border: 1px solid #235A59;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 28px;
}

.hero-label {
    color: #49DCC0;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 800;
    margin-top: 10px;
    margin-bottom: 8px;
}

.hero-description {
    color: #B7C8D6;
    font-size: 15px;
    line-height: 1.7;
}

/* Section labels */

.section-label {
    color: #49DCC0;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

/* Cards */

div[data-testid="stMetric"] {
    background: #142235;
    border: 1px solid #263B53;
    border-radius: 14px;
    padding: 20px;
}

div[data-testid="stMetricLabel"] {
    color: #AAB8CA !important;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 700;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(90deg, #13BFA5, #19D5B5);
    color: #071721 !important;
    border: none;
    border-radius: 10px;
    padding: 12px 20px;
    font-weight: 700;
    width: 100%;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #45E6C9;
    border: none;
    color: #071721 !important;
}

/* Download button */

.stDownloadButton > button {
    background: #193449;
    color: #53E0C1 !important;
    border: 1px solid #286A68;
    border-radius: 10px;
    font-weight: 600;
}

/* Upload area */

div[data-testid="stFileUploader"] {
    background: #142235;
    border: 1px dashed #3A6277;
    border-radius: 14px;
    padding: 16px;
}

/* Dividers */

hr {
    border-color: #26384D;
}

/* Info boxes */

div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */

.footer {
    text-align: center;
    color: #687B90;
    font-size: 12px;
    padding-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 15px 0 25px 0;">

        <div style="font-size: 34px;">🚗</div>

        <div style="
            font-size: 23px;
            font-weight: 800;
            color: #FFFFFF;
            letter-spacing: 1px;">
            ROADGUARD
        </div>

        <div style="
            font-size: 11px;
            color: #49DCC0;
            letter-spacing: 2px;
            font-weight: 700;">
            AI ROAD INTELLIGENCE
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Navigation")

    st.markdown("""
    <div style="line-height: 2.8;">
        <a href="#overview" class="nav-link">◈ &nbsp; Overview</a><br>
        <a href="#video-analysis" class="nav-link">◈ &nbsp; Video Analysis</a><br>
        <a href="#risk-analytics" class="nav-link">◈ &nbsp; Risk Analytics</a><br>
        <a href="#about-roadguard" class="nav-link">◈ &nbsp; About RoadGuard</a>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### System Information")

    st.markdown("""
    <div style="
        background: #172A3C;
        padding: 14px;
        border-radius: 12px;
        border: 1px solid #29445A;">

        <div style="color: #49DCC0; font-weight: 700;">
            ● READY
        </div>

        <div style="color: #AAB8CA; font-size: 12px; margin-top: 8px;">
            Road perception system<br>
            Video analysis engine<br>
            Lane detection module<br>
            Risk estimation module
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        color: #687B90;
        font-size: 11px;
        margin-top: 30px;">
        ROADGUARD AI<br>
        Intelligent Road Perception<br>
        Project 2026
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# MAIN HEADER
# =========================================================
st.markdown('<div id="overview"></div>', unsafe_allow_html=True)
st.html("""
<div class="hero">

    <div class="hero-label">
        INTELLIGENT ROAD PERCEPTION SYSTEM
    </div>

    <div class="hero-title">
        Road_Guard AI
    </div>

    <div class="hero-description">
        Analyze road videos, detect lane markings and estimate
        potential lane-boundary risks using computer vision.
    </div>

</div>
""")


# =========================================================
# VIDEO UPLOAD
# =========================================================
st.markdown('<div id="video-analysis"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-label">01 — VIDEO ANALYSIS</div>',
            unsafe_allow_html=True)

st.header("Upload your road video")

st.write(
    "Select a road video to start the lane detection "
    "and risk analysis process."
)

uploaded_file = st.file_uploader(
    "Choose a road video",
    type=["mp4", "avi", "mov"]
)


# =========================================================
# VIDEO PROCESSING
# =========================================================

if uploaded_file is not None:

    st.success(f"Video uploaded successfully: {uploaded_file.name}")

    if st.button("▶  ANALYZE ROAD VIDEO", use_container_width=True):

        input_path = None
        output_path = None
        h264_path = None

        try:

            # Save uploaded video temporarily

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".mp4"
            ) as input_file:

                input_file.write(uploaded_file.getvalue())
                input_path = input_file.name

            output_path = input_path + "_processed.mp4"
            h264_path = input_path + "_h264.mp4"

            # Process video

            with st.spinner(
                "Analyzing road video... Detecting lanes and evaluating risks."
            ):

                statistics = process_video(
                    input_path,
                    output_path
                )

            # Convert processed video to H.264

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

            st.success("Road video analysis completed successfully!")

            # =============================================
            # PROCESSED VIDEO
            # =============================================

            st.divider()

            st.markdown(
                '<div class="section-label">02 — ANALYSIS OUTPUT</div>',
                unsafe_allow_html=True
            )

            st.header("Processed Road Video")

            st.video(video_bytes)

            st.download_button(
                label="⬇ Download Processed Video",
                data=video_bytes,
                file_name="RoadGuard_Processed_Video.mp4",
                mime="video/mp4",
                use_container_width=True
            )

            # =============================================
            # STATISTICS
            # =============================================

            st.divider()

            st.markdown(
                '<div class="section-label">03 — PERFORMANCE OVERVIEW</div>',
                unsafe_allow_html=True
            )

            st.header("Road Analysis Dashboard")

            total_frames = statistics["total_frames"]
            detected_frames = statistics["detected_frames"]
            warning_frames = statistics["warning_frames"]

            if total_frames > 0:
                detection_rate = (
                    detected_frames / total_frames
                ) * 100
            else:
                detection_rate = 0

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "Total Frames",
                    f"{total_frames:,}"
                )

            with col2:
                st.metric(
                    "Detected Lane Frames",
                    f"{detected_frames:,}"
                )

            with col3:
                st.metric(
                    "Warning Frames",
                    f"{warning_frames:,}"
                )

            with col4:
                st.metric(
                    "Lane Detection Rate",
                    f"{detection_rate:.1f}%"
                )

            # =============================================
            # RISK DISTRIBUTION
            # =============================================

            st.divider()

            st.markdown(
                '<div class="section-label">04 — RISK ANALYTICS</div>',
                unsafe_allow_html=True
            )

            st.header("Risk Level Distribution")

            risk_counts = statistics["risk_counts"]

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("🟢 LOW RISK", risk_counts["LOW"])

            with col2:
                st.metric("🟠 MEDIUM RISK", risk_counts["MEDIUM"])

            with col3:
                st.metric("🔴 HIGH RISK", risk_counts["HIGH"])

            with col4:
                st.metric("⚪ UNKNOWN", risk_counts["UNKNOWN"])

            # =============================================
            # RISK CHART
            # =============================================
            st.markdown('<div id="video-analysis"></div>', unsafe_allow_html=True)
            st.subheader("Risk Analysis Chart")

            chart_data = {
                "Risk Level": [
                    "LOW",
                    "MEDIUM",
                    "HIGH",
                    "UNKNOWN"
                ],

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
                y="Number of Frames",
                color="#19D5B5"
            )

            # =============================================
            # DISCLAIMER
            # =============================================

            st.warning(
                "Risk warnings are experimental estimates based on "
                "image geometry. They are not validated driving-safety alerts."
            )

        except Exception as error:

            st.error(f"Processing error: {error}")

        finally:

            # Clean temporary files

            for path in [input_path, output_path, h264_path]:

                if path and os.path.exists(path):
                    os.remove(path)


# =========================================================
# EMPTY STATE
# =========================================================

else:

    st.info(
        "No video selected yet. Upload a road video above "
        "to start your analysis."
    )


# =========================================================
# FOOTER
# =========================================================
st.markdown('<div id="about-roadguard"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="footer">
    ROADGUARD AI © 2026<br>
    Intelligent Road Perception and Risk Detection System
</div>
""", unsafe_allow_html=True)
