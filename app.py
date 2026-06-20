import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AI Powered Lunar Explorer",
    layout="wide"
)

st.title("🌕 AI Powered Virtual Lunar Surface Explorer")
col1, col2, col3 = st.columns(3)

col1.metric("Landing Sites", "2")
col2.metric("Craters", "2")
col3.metric("Terrain Type", "3D")

st.sidebar.header("Mission Control")

mission = st.sidebar.selectbox(
    "Select Mission",
    [
        "Chandrayaan-3",
        "Apollo 11"
    ]
)
if mission == "Chandrayaan-3":
    st.success("India's historic lunar south pole landing mission.")
    
    st.markdown("""
### Mission Details
- Country: India
- Agency: ISRO
- Landing Year: 2023
- Landing Region: Lunar South Pole
- Status: Successful
""")
    st.success("India's historic lunar south pole landing mission.")

if mission == "Apollo 11":
    st.success("First human landing on the Moon.")
    
    st.markdown("""
### Mission Details
- Country: USA
- Agency: NASA
- Landing Year: 1969
- Astronauts: Neil Armstrong, Buzz Aldrin
- Status: Successful
""")
    st.success("First human landing on the Moon.")

st.subheader("Interactive Moon Surface")

with open("moon_explorer.html", "r", encoding="utf-8") as f:
    html_data = f.read()

components.html(
    html_data,
    height=800,
    scrolling=True
)