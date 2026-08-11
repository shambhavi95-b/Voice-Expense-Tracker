import streamlit as st

st.set_page_config(
    page_title="Voice Expense Tracker",
    page_icon="💰"
)

st.title("💰 Voice Expense Tracker")

st.markdown(
    "### Upload your voice recording"
)

st.info(
    "Record your expenses in your voice and upload the audio file here."
)

uploaded_file = st.file_uploader(
    "🎤 Choose your audio file",
    type=["mp3", "wav", "m4a", "mpeg"],
    accept_multiple_files=False
)

if uploaded_file:

    st.success("✅ Audio file received!")

    st.write("**File name:**", uploaded_file.name)
    st.write("**File type:**", uploaded_file.type)
    st.write("**File size:**", f"{uploaded_file.size / 1024:.2f} KB")

    st.markdown("### 🎧 Your Audio")

    st.audio(
        uploaded_file,
        format=uploaded_file.type
    )

    st.markdown("### Next step")

    st.info(
        "The audio is ready to be sent to Gemini for transcription."
    )