
import streamlit as st

st.set_page_config(
    page_title="HC-SR04 Distance Alert",
    page_icon="📡",
    layout="centered"
)

st.title("📡 HC-SR04 Ultrasonic Distance Alert")
st.write("Simulate measuring distance and activating an alert.")

st.subheader("Sensor Settings")

distance = st.slider(
    "Obstacle distance (cm)",
    min_value=1,
    max_value=400,
    value=100,
    step=1
)

threshold = st.slider(
    "Warning threshold (cm)",
    min_value=5,
    max_value=100,
    value=20,
    step=1
)

st.metric("Measured Distance", f"{distance} cm")
st.metric("Warning Threshold", f"{threshold} cm")

st.divider()

if distance < threshold:
    st.error("OBSTACLE TOO CLOSE!")
    st.write("🔴 LED: ON")
    st.write("🔊 Buzzer: ON")
    st.write("Warning: The obstacle is inside the threshold.")
else:
    st.success("DISTANCE SAFE")
    st.write("⚫ LED: OFF")
    st.write("🔇 Buzzer: OFF")
    st.write("The obstacle is outside the warning threshold.")

st.caption(
    "This is a visual simulation only. "
    "It does not directly control a physical Arduino."
)
