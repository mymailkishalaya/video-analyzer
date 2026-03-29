import streamlit as st
import os
from video_processor import extract_video_info
from transcript_generator import generate_transcript
from summary_generator import generate_key_points

# Page configuration
st.set_page_config(
    page_title="Video Transcript & Summary",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title
st.title("🎥 Video Transcript & Summary Generator")
st.markdown("Extract transcripts and generate key points from YouTube videos")

st.markdown("---")

# Sidebar for settings
st.sidebar.title("⚙️ Settings")
api_key = st.sidebar.text_input(
    "🔑 OpenAI API Key",
    type="password",
    help="Get your key from https://platform.openai.com/api-keys"
)

if api_key:
    os.environ["OPENAI_API_KEY"] = api_key

# Main interface
st.header("📝 Enter YouTube URL")

col1, col2 = st.columns([4, 1])
with col1:
    video_url = st.text_input(
        "Paste a YouTube URL:",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed"
    )
with col2:
    analyze_button = st.button("▶️ Analyze", use_container_width=True)

# Process the video
if video_url and analyze_button:
    if not api_key:
        st.error("❌ Please enter your OpenAI API key in the sidebar first!")
    else:
        st.markdown("---")
        
        try:
            # Step 1: Extract video info
            st.info("📥 Extracting video information...")
            video_info = extract_video_info(video_url)
            
            if not video_info:
                st.error("❌ Could not extract video. Please check the URL.")
            else:
                st.success(f"✅ Video extracted: {video_info['title']}")
                
                # Display video info
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Duration", video_info['duration'])
                with col2:
                    st.metric("Channel", video_info['channel'][:20] + "..." if len(video_info['channel']) > 20 else video_info['channel'])
                with col3:
                    st.metric("Upload Date", video_info['upload_date'])
                
                st.markdown("---")
                
                # Step 2: Generate transcript
                st.info("🎙️ Generating transcript (this may take a few minutes)...")
                transcript = generate_transcript(video_url)
                
                if transcript:
                    st.success("✅ Transcript generated successfully!")
                    
                    # Display transcript in expandable section
                    with st.expander("📄 Full Transcript"):
                        st.text_area(
                            "Transcript:",
                            transcript,
                            height=300,
                            disabled=True
                        )
                    
                    st.markdown("---")
                    
                    # Step 3: Generate key points
                    st.info("💡 Generating elaborated key points...")
                    key_points = generate_key_points(transcript)
                    
                    if key_points:
                        st.success("✅ Key points generated!")
                        
                        st.header("📌 Key Points & Summary")
                        st.markdown(key_points)
                        
                        # Download buttons
                        st.markdown("---")
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.download_button(
                                label="📥 Download Transcript",
                                data=transcript,
                                file_name=f"{video_info['title']}_transcript.txt"
                            )
                        
                        with col2:
                            st.download_button(
                                label="📥 Download Summary",
                                data=key_points,
                                file_name=f"{video_info['title']}_summary.md"
                            )
                    else:
                        st.error("❌ Failed to generate key points. Check your API key.")
                else:
                    st.error("❌ Failed to generate transcript.")
        
        except Exception as e:
            st.error(f"❌ Error processing video: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
#### 📚 How to use:
1. Get OpenAI API Key from https://platform.openai.com/api-keys
2. Paste your key in the sidebar
3. Paste a YouTube URL
4. Click "Analyze"
5. Wait for transcript and key points to generate
""")
