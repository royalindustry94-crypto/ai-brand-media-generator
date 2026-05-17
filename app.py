import streamlit as st
import requests
import json
from datetime import datetime
import time

# Set page config
st.set_page_config(
    page_title="AI Brand Generator",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
        .main {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .stButton > button {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 10px 30px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            width: 100%;
            transition: transform 0.2s;
        }
        .stButton > button:hover {
            transform: scale(1.05);
        }
        .title {
            color: white;
            text-align: center;
            font-size: 48px;
            font-weight: bold;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .subtitle {
            color: rgba(255,255,255,0.9);
            text-align: center;
            font-size: 18px;
            margin-bottom: 30px;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">🎨 AI Brand Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Create stunning AI-generated images for your brand</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Model selection
    model = st.selectbox(
        "Select Model",
        ["Stable Diffusion XL", "DALL-E 3", "Midjourney"]
    )
    
    # Image size
    size = st.selectbox(
        "Image Size",
        ["512x512", "768x768", "1024x1024"]
    )
    
    # Steps/Quality
    steps = st.slider(
        "Quality (Steps)",
        min_value=20,
        max_value=50,
        value=30,
        step=5
    )
    
    # Guidance scale
    guidance = st.slider(
        "Creativity",
        min_value=0.0,
        max_value=20.0,
        value=7.5,
        step=0.5
    )
    
    st.divider()
    st.info("💡 Tip: Be specific with your prompts for better results!")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("✍️ Describe Your Brand Image")
    
    prompt = st.text_area(
        "Enter your prompt:",
        placeholder="e.g., A modern tech company logo with blue and purple gradients, minimalist design, professional",
        height=120,
        label_visibility="collapsed"
    )
    
    col_btn1, col_btn2, col_btn3 = st.columns(3)
    
    with col_btn1:
        generate_btn = st.button("🚀 Generate Image", use_container_width=True)
    
    with col_btn2:
        st.button("🎲 Random Prompt", use_container_width=True)
    
    with col_btn3:
        st.button("💾 Save", use_container_width=True)

with col2:
    st.subheader("📊 Stats")
    
    stat1, stat2 = st.columns(2)
    with stat1:
        st.metric("Images Generated", "0")
    with stat2:
        st.metric("Time Avg", "45s")
    
    st.metric("Queue Position", "1st")

# Generate image section
if generate_btn and prompt:
    st.divider()
    
    # Show loading state
    with st.spinner("🎨 Generating your image... This may take a minute"):
        # Create placeholder for image
        image_placeholder = st.empty()
        
        # Simulate generation (in production, call actual API)
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            progress_bar.progress(i + 1)
            status_text.text(f"Processing: {i + 1}%")
            time.sleep(0.02)
        
        # Show success message
        st.success("✅ Image generated successfully!")
        
        # Placeholder for actual image
        st.info("📸 Image would display here (API integration needed)")
        
        # Show details
        with st.expander("📋 Generation Details"):
            col1, col2 = st.columns(2)
            with col1:
                st.text(f"Model: {model}")
                st.text(f"Size: {size}")
            with col2:
                st.text(f"Steps: {steps}")
                st.text(f"Guidance: {guidance}")
            
            st.text(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Download button
        st.download_button(
            label="⬇️ Download Image",
            data="image_data_here",
            file_name="brand_image.png",
            mime="image/png"
        )

elif generate_btn and not prompt:
    st.warning("⚠️ Please enter a prompt first!")

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: rgba(255,255,255,0.7); margin-top: 30px;'>
        <p>🚀 Built with Streamlit | Powered by AI</p>
        <p style='font-size: 12px;'>© 2026 AI Brand Generator</p>
    </div>
""", unsafe_allow_html=True)
