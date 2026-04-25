import streamlit as st
import pickle
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Lifestyle Health Intelligence", layout="wide")

model = pickle.load(open("model.pkl", "rb"))

st.markdown("""
<h1 style="font-size:36px; font-weight:600; margin-bottom:0;">
Lifestyle Health Intelligence
</h1>
<p style="color:#9ca3af; margin-top:5px;">
Analyze lifestyle patterns and predict health risk using data-driven insights.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

st.sidebar.markdown("### Input Parameters")

sleep = st.sidebar.slider("Sleep Duration (hours)", 0.0, 12.0, 7.0)
stress = st.sidebar.slider("Stress Level (0-10)", 0, 10, 5)
activity = st.sidebar.slider("Physical Activity Level", 0, 100, 50)
quality = st.sidebar.slider("Sleep Quality (1-10)", 1, 10, 5)
heart = st.sidebar.slider("Heart Rate", 50, 120, 70)
steps = st.sidebar.slider("Daily Steps", 0, 15000, 5000)

input_data = np.array([[sleep, stress, activity, quality, heart, steps]])
result = model.predict(input_data)[0]

issues = []

if sleep < 7:
    issues.append("Low Sleep")

if stress > 6:
    issues.append("High Stress")

if activity < 40:
    issues.append("Low Physical Activity")

if steps < 5000:
    issues.append("Low Daily Movement")

if heart > 90:
    issues.append("Elevated Heart Rate")

st.markdown("### Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Sleep Duration", f"{sleep:.1f} hrs")
col2.metric("Stress Level", stress)
col3.metric("Activity Level", activity)
col4.metric("Daily Steps", steps)

st.markdown("---")

st.markdown("### Prediction Result")

if result == "Critical":
    st.error("Critical health risk detected. Immediate lifestyle adjustments are recommended.")
elif result == "At Risk":
    st.warning("Moderate health risk detected. Improvements in lifestyle are advised.")
else:
    st.success("Healthy lifestyle detected. Maintain and continue improving your habits.")

tab1, tab2 = st.tabs(["Insights", "Recommendations"])

with tab1:
    st.markdown("### Lifestyle Comparison")

    df_plot = pd.DataFrame({
        "Feature": ["Sleep", "Stress", "Activity", "Steps"],
        "Your Value": [
            sleep / 12,
            stress / 10,
            activity / 100,
            steps / 15000
        ],
        "Recommended": [
            7/12,
            3/10,
            60/100,
            8000/15000
        ]
    })

    fig = px.bar(
        df_plot,
        x="Feature",
        y=["Your Value", "Recommended"],
        barmode="group",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.markdown("### Recommendations")

    if result == "Healthy" and len(issues) == 0:
        st.success("Your lifestyle parameters are well balanced. Maintain and continue improving your habits.")

    else:
        st.markdown("#### Areas Needing Improvement")

        if len(issues) == 0:
            st.write("- General lifestyle optimization recommended based on overall risk level")
        else:
            for issue in issues:
                st.write(f"- {issue}")

        st.markdown("#### Suggested Actions")

        if result != "Healthy":
            st.write("- Improve overall lifestyle balance to reduce health risk")

        if "Low Sleep" in issues:
            st.write("- Maintain 7–9 hours of sleep daily")

        if "High Stress" in issues:
            st.write("- Practice stress management techniques")

        if "Low Physical Activity" in issues:
            st.write("- Increase physical activity (30–60 minutes/day)")

        if "Low Daily Movement" in issues:
            st.write("- Aim for at least 8000 steps per day")

        if "Elevated Heart Rate" in issues:
            st.write("- Monitor cardiovascular health and maintain fitness")

st.markdown("---")
st.caption("Data Mining Project | Lifestyle Health Intelligence System")