import streamlit as st
from pathlib import Path
from PIL import Image

def main():
    st.set_page_config(page_title="Global ReadyAI App", page_icon="🌍", layout="centered")
    st.markdown("""
        <style>
            body {
                background-color: black;
                color: #39ff14;
                font-family: 'Orbitron', sans-serif;
            }
            .css-18e3th9 {
                background-color: #0d0d0d;
            }
        </style>
    """, unsafe_allow_html=True)

    st.title("👽 ReadyAI: Voice to Intelligence Interface")
    st.write("Convert speech to text and summarize it — powered by open-source tech!")

    audio_file = st.file_uploader("🎤 Upload your audio file (WAV/MP3)", type=["wav", "mp3"])
    
    if audio_file is not None:
        st.success("✅ Audio file uploaded. Processing...")
        st.info("🔧 This is a placeholder. Add actual processing code here.")
    
    st.markdown("---")
    st.subheader("💗 Support This Project")
    st.markdown("**PayPal:** [subratbiswal1331@gmail.com](mailto:subratbiswal1331@gmail.com)")
    image_path = Path("assets/qr_code.png")
    if image_path.exists():
        qr_img = Image.open(image_path)
        st.image(qr_img, caption="Scan to Support via UPI", width=250)

if __name__ == "__main__":
    main()