import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import time

st.set_page_config(
    page_title="AI Brand Media Generator",
    page_icon="🎨",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton > button {
        background-color: #667eea;
        color: white;
        font-size: 16px;
        padding: 10px 30px;
        border-radius: 5px;
        border: none;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #764ba2;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🎨 AI Brand Media Generator</h1>
    <p>Generate stunning images for your brand</p>
</div>
""", unsafe_allow_html=True)

# Sidebar settings
with st.sidebar:
    st.header("⚙️ Settings")
    model = st.selectbox(
        "Select Model",
        ["Stable Diffusion", "DALL-E 3", "Midjourney"]
    )
    steps = st.slider("Quality Steps", 20, 50, 30)
    style = st.selectbox(
        "Art Style",
        ["Photorealistic", "Oil Painting", "Digital Art", "3D Render", "Illustration"]
    )

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📝 Create Your Image")
    prompt = st.text_area(
        "Enter your image description:",
        placeholder="e.g., A futuristic city at sunset with flying cars and neon lights...",
        height=150
    )
    
    # Advanced options
    with st.expander("🎯 Advanced Options"):
        width = st.selectbox("Width", [512, 768, 1024])
        height = st.selectbox("Height", [512, 768, 1024])
        negative_prompt = st.text_area(
            "Negative prompt (what to avoid):",
            placeholder="e.g., blurry, low quality, distorted...",
            height=80
        )

with col2:
    st.subheader("📊 Stats")
    st.metric("Model", model)
    st.metric("Quality", f"{steps} steps")
    st.metric("Style", style)

# Generate button
if st.button("🚀 Generate Image", use_container_width=True):
    if not prompt.strip():
        st.error("❌ Please enter a prompt!")
    else:
        with st.spinner("✨ Generating your amazing image..."):
            # Simulate image generation
            progress_bar = st.progress(0)
            for i in range(100):
                time.sleep(0.02)
                progress_bar.progress(i + 1)
            
            # Display success message
            st.success("✅ Image generated successfully!")
            
            # Create a placeholder image
            img = Image.new('RGB', (512, 512), color=(100, 100, 255))
            st.image(img, caption=f"Generated: {prompt[:50]}...", use_column_width=True)
            
            # Download button
            col1, col2, col3 = st.columns(3)
            with col1:
                st.button("📥 Download PNG")
            with col2:
                st.button("📥 Download JPG")
            with col3:
                st.button("🔄 Regenerate")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p>🎨 AI Brand Media Generator | Powered by Streamlit</p>
    <p style='font-size: 12px;'>Generate professional brand images with AI</p>
</div>
""", unsafe_allow_html=True)
