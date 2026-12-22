
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Visual Quality Inspection",
    page_icon="🏭",
    layout="centered"
)

# Load the trained CNN model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("casting_quality_model.keras")

model = load_model()

# Application title
st.title("🏭 Automated Visual Quality Inspection System")

st.write(
    "Upload a casting product image to check whether "
    "the product is acceptable or defective."
)

st.divider()

# Upload image
uploaded_file = st.file_uploader(
    "Upload Product Image",
    type=["jpg", "jpeg", "png", "bmp"]
)

if uploaded_file is not None:

    # Read and display uploaded image
    image = Image.open(uploaded_file).convert("RGB")

    st.subheader("Uploaded Product Image")
    st.image(image, caption="Product Image", width=350)

    # Preprocess image
    img = image.resize((256, 256))

    img_array = np.array(img, dtype=np.float32) / 255.0

    img_array = np.expand_dims(img_array, axis=0)

    # Make prediction
    prediction = float(
        model.predict(img_array, verbose=0)[0][0]
    )

    st.divider()

    # Display prediction result
    st.subheader("Inspection Results")

    if prediction >= 0.5:

        result = "Defective"

        st.error("⚠️ Defective Product Detected")

    else:

        result = "Acceptable"

        st.success("✅ Product is Acceptable")

    st.write("**Predicted Class:**", result)

    st.info(
        "This is an AI-assisted inspection result. "
        "Verify uncertain or safety-critical products "
        "using appropriate quality-control procedures."
    )
