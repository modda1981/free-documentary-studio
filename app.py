
import streamlit as st

st.set_page_config(
    page_title="Free Documentary Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Free Documentary Studio")
st.subheader("Create long-form documentaries for free")

topic = st.text_input(
    "Enter your documentary topic",
    placeholder="Example: The History of Ancient Egypt"
)

duration = st.selectbox(
    "Documentary duration",
    ["20 minutes", "25 minutes", "30 minutes"]
)

style = st.selectbox(
    "Documentary style",
    ["Historical", "Educational", "Investigative", "Nature"]
)

if st.button("Generate Documentary"):
    if topic.strip():
        st.success("Your documentary project is ready to be planned!")
        st.write("Topic:", topic)
        st.write("Duration:", duration)
        st.write("Style:", style)
    else:
        st.warning("Please enter a documentary topic.")
