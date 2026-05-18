import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np

# Load the custom model
model = tf.keras.models.load_model('rice_cnnmodel.h5')
class_names = ['Arborio', 'Basmati', 'Ipsala', 'Jasmine', 'Karacadag']

st.title("🌾 Rice Variety Classifier (Custom CNN)")
st.write("Upload an image of a rice grain to identify its variety using our custom-built model.")

uploaded_file = st.file_uploader("Choose a rice image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_column_width=True)
    
    # Preprocessing to match your 13s/epoch model settings
    img = image.resize((224, 224)) # Adjust if you used a different size (e.g., 170x170)
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])

    st.success(f"Prediction: **{class_names[np.argmax(score)]}**")
    st.info(f"Confidence: {100 * np.max(score):.2f}%")