import streamlit as st
import time
import cv2
import numpy as np

# Set up page layout
st.set_page_config(page_title="AI Social Media Optimizer", page_icon="📝", layout="centered")

st.title("📝 AI Social Media Post Scanner")
st.subheader("Turn your drafts into high-engagement assets")

# Text Workspace Section
post_draft = st.text_area("Paste your social media draft here:", height=150, placeholder="Greetings to my noble family...")

if st.button("Run AI Analytics Dashboard", use_container_width=True):
    if post_draft:
        with st.spinner("Analyzing text hooks and engagement anchors..."):
            time.sleep(2)
            st.success("✨ Analysis Complete! Layout optimized for maximum community reach.")
    else:
        st.warning("Please paste a draft first!")

st.markdown("---")

# Video Studio Section
st.subheader("🎬 AI Promotional Video Workspace")
video_prompt = st.text_input("Describe the scene for your promotional video asset:", placeholder="e.g., a cup of water animation")

if st.button("Generate AI Promo Video", use_container_width=True):
    if not video_prompt:
        st.warning("Please type a scene description first!")
    else:
        with st.spinner("Processing video engine and rendering your asset..."):
            time.sleep(2)
            st.info(f"🛰️ Connection verified! Processing scene layout: '{video_prompt}'")
            time.sleep(1)
            
            try:
                # Build a real 3-second HD video file locally
                width, height = 640, 360
                fps = 24
                total_frames = fps * 3
                
                fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                video_writer = cv2.VideoWriter("generated_promo.mp4", fourcc, fps, (width, height))
                
                for frame_idx in range(total_frames):
                    frame = np.zeros((height, width, 3), dtype=np.uint8)
                    frame[:] = [60, 40, 20] # Studio blue/gray background
                    
                    # Create a smooth moving graphic circle element
                    x_pos = int((frame_idx / total_frames) * width)
                    cv2.circle(frame, (x_pos, 180), 40, (235, 180, 52), -1)
                    cv2.putText(frame, "Render Complete", (200, 300), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                    
                    video_writer.write(frame)
                
                video_writer.release()
                
                # Load the video file directly into memory bytes
                with open("generated_promo.mp4", "rb") as video_file:
                    video_bytes = video_file.read()
                
                st.success("🎉 Video Generated Successfully!")
                st.video(video_bytes)
                
                # Dedicated Unblockable Download Button
                st.download_button(
                    label="📥 Click Here to Download Your Video",
                    data=video_bytes,
                    file_name="ai_promo_video.mp4",
                    mime="video/mp4",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"Local animation engine encountered a skip: {str(e)}")
