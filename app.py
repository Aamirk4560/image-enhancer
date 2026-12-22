import streamlit as st
from PIL import UnidentifiedImageError

from filters import ADJUSTABLE, FILTERS, apply_filter, draw_text, load_image, to_bytes

st.set_page_config(page_title="Image Enhancer", page_icon="🖼️", layout="wide")
st.title("🖼️ Image Enhancer")

uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])
if uploaded is None:
    st.info("Upload a JPG or PNG to start editing.")
    st.stop()

try:
    original = load_image(uploaded)
except (UnidentifiedImageError, OSError):
    st.error("This file could not be read as an image.")
    st.stop()

st.sidebar.header("Filter")
name = st.sidebar.selectbox("Filter", FILTERS)
strength = 1.0
if name in ADJUSTABLE:
    low, high, default = ADJUSTABLE[name]
    strength = st.sidebar.slider("Strength", low, high, default)
edited = apply_filter(original, name, strength)

st.sidebar.header("Text")
text = st.sidebar.text_input("Text to add")
if text:
    size = st.sidebar.slider("Font size", 10, 200, 40)
    color = st.sidebar.color_picker("Text color", "#FFFFFF")
    x = st.sidebar.slider("X position", 0, edited.width, 0)
    y = st.sidebar.slider("Y position", 0, edited.height, 0)
    edited = draw_text(edited, text, (x, y), size, color)

before, after = st.columns(2)
before.image(original, caption="Original")
after.image(edited, caption="Edited")

st.sidebar.header("Download")
image_format = st.sidebar.selectbox("Format", ["PNG", "JPEG"])
st.sidebar.download_button(
    "Download edited image",
    data=to_bytes(edited, image_format),
    file_name=f"edited_image.{image_format.lower()}",
    mime=f"image/{image_format.lower()}",
)
