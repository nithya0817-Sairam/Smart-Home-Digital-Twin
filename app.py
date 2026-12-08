import streamlit as st
import pandas as pd
import random
import plotly.express as px
from streamlit_autorefresh import st_autorefresh
from datetime import datetime

# 1. PAGE CONFIGURATION (Must be the very first Streamlit command)
st.set_page_config(
    page_title="Smart Classroom Digital Twin",
    page_icon="🏫",
    layout="wide"
)

# 2. DASHBOARD TITLE
st.title("🏫 Smart Classroom Digital Twin")
st.write("A simulated IoT-based digital twin for monitoring classroom environmental conditions.")
st.divider()

# 3. AUTOMATIC REFRESH (Every 3 seconds = 3000 ms)
st_autorefresh(interval=3000, key="classroom_refresh")

# 4. INITIALIZE SENSOR HISTORY
if "sensor_data" not in st.session_state:
    st.session_state.sensor_data = []

# 5. SIMULATE SENSOR DATA
temperature = round(random.uniform(24, 35), 1)
humidity = round(random.uniform(40, 85), 1)
students = random.randint(10, 60)
light = random.randint(100, 1000)
aqi = random.randint(20, 200)
current_time = datetime.now().strftime("%H:%M:%S")

# 6. STORE SENSOR READINGS
new_reading = {
    "Time": current_time,
    "Temperature": temperature,
    "Humidity": humidity,
    "Students": students,
    "Light": light,
    "AQI": aqi
}
st.session_state.sensor_data.append(new_reading)
st.session_state.sensor_data = st.session_state.sensor_data[-20:]

# 7. FIVE SENSOR READINGS (Aligned in 5 equal columns)
st.subheader("📊 Live Classroom Sensor Readings")
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("🌡️ Temperature", f"{temperature} °C")
col2.metric("💧 Humidity", f"{humidity} %")
col3.metric("👨‍🎓 Students", students)
col4.metric("💡 Light", f"{light} lux")
col5.metric("🌬️ AQI", aqi)

st.divider()

# 8. PREPARE HISTORY DATA
history_df = pd.DataFrame(st.session_state.sensor_data)

# 9. TEMPERATURE & HUMIDITY GRAPHS (Side-by-side clean layout)
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("🌡️ Temperature Monitoring")
    fig_temp = px.line(
        history_df,
        x="Time",
        y="Temperature",
        markers=True,
        title="Classroom Temperature Trend (°C)"
    )
    st.plotly_chart(fig_temp, use_container_width=True)

with chart_col2:
    st.subheader("💧 Humidity Monitoring")
    fig_humidity = px.line(
        history_df,
        x="Time",
        y="Humidity",
        markers=True,
        title="Classroom Humidity Trend (%)"
    )
    st.plotly_chart(fig_humidity, use_container_width=True)

st.divider()

# 10. CLASSROOM ENVIRONMENT STATUS
st.subheader("🚦 Classroom Environment Status")
status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:
    if temperature <= 28:
        st.success("Temperature: Comfortable")
    elif temperature <= 32:
        st.warning("Temperature: Moderate")
    else:
        st.error("Temperature: High")

with status_col2:
    if 40 <= humidity <= 70:
        st.success("Humidity: Comfortable")
    else:
        st.warning("Humidity: Outside preferred range")

with status_col3:
    if aqi <= 50:
        st.success("Air Quality: Good")
    elif aqi <= 100:
        st.info("Air Quality: Moderate")
    else:
        st.error("Air Quality: Poor")

st.divider()

# 11. VIRTUAL CLASSROOM REPRESENTATION
st.subheader("🏫 Virtual Classroom Representation")
classroom_col1, classroom_col2 = st.columns(2)

with classroom_col1:
    st.markdown("### Classroom Layout Summary")
    st.info(
        f"**Classroom Digital Twin (Active)**\n\n"
        f"- **Temperature:** {temperature} °C\n"
        f"- **Humidity:** {humidity} %\n"
        f"- **Students Present:** {students}\n"
        f"- **Light Intensity:** {light} lux\n"
        f"- **Air Quality Index:** {aqi}"
    )

with classroom_col2:
    st.markdown("### Classroom Occupancy & Lighting")
    if students <= 20:
        occupancy_status = "Low Occupancy"
    elif students <= 40:
        occupancy_status = "Moderate Occupancy"
    else:
        occupancy_status = "High Occupancy"

    st.metric("Students Present", f"{students} / 60")
    st.write("**Occupancy Status:**", occupancy_status)
    st.progress(min(students / 60, 1.0), text="Classroom Capacity")

    if light < 300:
        st.warning("Lighting level is low.")
    else:
        st.success("Lighting level is adequate.")

st.divider()

# 12. SENSOR DATA HISTORY TABLE
st.subheader("📋 Sensor Data History (Latest 20 Readings)")
st.dataframe(history_df, use_container_width=True, hide_index=True)

# 13. DOWNLOAD SENSOR DATA
csv_data = history_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Sensor Data (CSV)",
    data=csv_data,
    file_name="smart_classroom_sensor_data.csv",
    mime="text/csv"
)