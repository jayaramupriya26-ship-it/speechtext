import os
import speech_recognition as sr
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Speech to Text Converter", page_icon="🎙️", layout="centered"
)

st.title("🎙️ Speech to Text Converter")
st.write(
    "Upload an audio file (`.wav` or `.mp3`) to convert spoken language into text."
)

# File Uploader
uploaded_file = st.file_uploader(
    "Choose an audio file", type=["wav", "mp3", "flac"]
)

if uploaded_file is not None:
    # Display Audio Player
    st.audio(uploaded_file)

    # Save temporary file for recognition library
    temp_path = "temp_audio.wav"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Transcription Trigger
    if st.button("Convert Speech to Text", type="primary"):
        recognizer = sr.Recognizer()

        with st.spinner("Transcribing audio..."):
            try:
                with sr.AudioFile(temp_path) as source:
                    audio_data = recognizer.record(source)
                    text = recognizer.recognize_google(audio_data)

                st.success("Conversion successful!")
                st.text_area("Transcribed Text", value=text, height=150)

                # Download Transcribed Text
                st.download_button(
                    label="📥 Download Text",
                    data=text,
                    file_name="transcription.txt",
                    mime="text/plain",
                )

            except sr.UnknownValueError:
                st.error("Unable to recognize speech. Please ensure clear audio.")
            except sr.RequestError as e:
                st.error(f"Could not request results from service: {e}")
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

    # Clean up temporary file
    if os.path.exists(temp_path):
        os.remove(temp_path)