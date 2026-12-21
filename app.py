import streamlit as st

st.title("Campus Drain Photo Upload Test")
st.write("Upload 1 drain photo to test live upload.")

uploaded_file = st.file_uploader("Choose 1 photo", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Drain Photo", use_container_width=True)
    st.success("1-photo upload works live!")
