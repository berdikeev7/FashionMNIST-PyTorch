import streamlit as st
import requests

st.title('Fashion MNIST Dataset')
uploaded_file = st.file_uploader("Upload image",type=["png", "jpg", "jpeg"])
if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image")
    files = {"file": uploaded_file.getvalue()}
    response = requests.post("http://127.0.0.1:8042/predict",files=files)
    if response.status_code == 200:
        result = response.json()
        st.success(f"Predict: {result['Answer']}")
    else:
        st.error("Error")