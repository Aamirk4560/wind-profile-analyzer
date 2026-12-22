import plotly.express as px
import streamlit as st

from profile_data import HEIGHT, SPEED, from_csv, from_text

st.set_page_config(page_title="Wind Profile Analyzer", page_icon="🌬️")
st.title("🌬️ Wind Profile Analyzer")
st.write("Plot how wind speed changes with height.")

st.sidebar.header("Measurements")
method = st.sidebar.radio("Input method", ["Manual entry", "Upload CSV"])

try:
    if method == "Manual entry":
        heights = st.sidebar.text_input("Heights (m)", "10, 20, 30")
        speeds = st.sidebar.text_input("Wind speeds (m/s)", "5, 8, 12")
        data = from_text(heights, speeds)
    else:
        uploaded = st.sidebar.file_uploader("CSV file", type="csv")
        if uploaded is None:
            st.info("Upload a CSV with 'Height' and 'Wind Speed' columns.")
            st.stop()
        data = from_csv(uploaded)
except ValueError as error:
    st.error(str(error))
    st.stop()

st.sidebar.header("Chart style")
color = st.sidebar.color_picker("Line color", "#1f77b4")
dash = st.sidebar.selectbox("Line style", ["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"])
size = st.sidebar.slider("Marker size", 5, 20, 10)
symbol = st.sidebar.selectbox(
    "Marker symbol", ["circle", "square", "diamond", "cross", "x", "triangle-up", "triangle-down"]
)

figure = px.line(data, x=SPEED, y=HEIGHT, markers=True, title="Wind profile")
figure.update_traces(line=dict(color=color, dash=dash), marker=dict(size=size, symbol=symbol))
figure.update_layout(xaxis_title="Wind speed (m/s)", yaxis_title="Height (m)")
st.plotly_chart(figure)

fastest = data.loc[data[SPEED].idxmax()]
left, right = st.columns(2)
left.metric("Mean wind speed", f"{data[SPEED].mean():.2f} m/s")
right.metric("Strongest wind", f"{fastest[SPEED]:.2f} m/s", f"at {fastest[HEIGHT]:g} m", delta_color="off")
