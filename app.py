import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import pandas as pd
import json
import re

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("❌ GEMINI_API_KEY not found in .env file")
    st.stop()

client = genai.Client(api_key=API_KEY)


# -----------------------------
# Streamlit Page
# -----------------------------
st.set_page_config(
    page_title="Voice Expense Tracker",
    page_icon="💰"
)

st.title("💰 Voice Expense Tracker")

st.write(
    "🎤 Upload a voice recording containing your expenses. "
    "Gemini will transcribe and categorize them."
)


# -----------------------------
# Upload Audio
# -----------------------------
uploaded_file = st.file_uploader(
    "🎤 Upload your expense voice recording",
    type=["mp3", "wav", "m4a", "ogg", "aac", "flac"]
)


# -----------------------------
# If audio uploaded
# -----------------------------
if uploaded_file is not None:

    st.success("✅ Voice file uploaded successfully!")

    st.write("**File name:**", uploaded_file.name)
    st.write("**File type:**", uploaded_file.type)

    # Play audio
    st.audio(
        uploaded_file,
        format=uploaded_file.type
    )

    # -----------------------------
    # Process Button
    # -----------------------------
    if st.button("🚀 Process Expenses"):

        with st.spinner("🎧 Processing your voice..."):

            try:

                # Get file extension
                file_name = uploaded_file.name.lower()

                # Determine MIME type
                if file_name.endswith(".mp3"):
                    mime_type = "audio/mp3"

                elif file_name.endswith(".wav"):
                    mime_type = "audio/wav"

                elif file_name.endswith(".m4a"):
                    mime_type = "audio/mp4"

                elif file_name.endswith(".ogg"):
                    mime_type = "audio/ogg"

                elif file_name.endswith(".aac"):
                    mime_type = "audio/aac"

                elif file_name.endswith(".flac"):
                    mime_type = "audio/flac"

                else:
                    st.error("❌ Unsupported audio format")
                    st.stop()


                # -----------------------------
                # Save uploaded file temporarily
                # -----------------------------
                temp_file = "temp_audio"

                with open(temp_file, "wb") as f:
                    f.write(uploaded_file.getbuffer())


                # -----------------------------
                # Upload audio to Gemini
                # -----------------------------
                st.info("📤 Uploading audio to Gemini...")

                audio_file = client.files.upload(
                       file=temp_file,
                    config={
                           "mime_type": mime_type
                           }
                        )

                st.success("✅ Audio uploaded to Gemini!")


                # -----------------------------
                # Prompt
                # -----------------------------
                prompt = """
You are an expense tracking assistant.

Listen carefully to the uploaded audio.

The user will speak about their expenses.

Extract every expense mentioned.

Categorize each expense into one of these categories:

Food
Clothes
Travel
Shopping
Bills
Education
Entertainment
Health
Rent
Other

Return ONLY valid JSON.

Use exactly this format:

[
    {
        "Expense": "Pizza",
        "Category": "Food",
        "Amount": 250
    },
    {
        "Expense": "Shirt",
        "Category": "Clothes",
        "Amount": 800
    }
]

Rules:

1. Do not add expenses that were not spoken.
2. Extract all expenses.
3. Convert spoken numbers into numeric amounts.
4. Category should be one of the categories listed above.
5. Amount must be a number.
6. Return only JSON.
"""


                # -----------------------------
                # Send audio to Gemini
                # -----------------------------
                st.info("🤖 Gemini is analyzing your voice...")

                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=[
                        prompt,
                        audio_file
                    ]
                )


                # -----------------------------
                # Get Gemini response
                # -----------------------------
                result = response.text

                st.subheader("📝 Gemini Response")

                st.write(result)


                # -----------------------------
                # Clean JSON
                # -----------------------------
                result = result.strip()

                result = result.replace("```json", "")
                result = result.replace("```", "")
                result = result.strip()


                # -----------------------------
                # Convert JSON to Python
                # -----------------------------
                expenses = json.loads(result)


                # -----------------------------
                # Create DataFrame
                # -----------------------------
                df = pd.DataFrame(expenses)


                # -----------------------------
                # Add total
                # -----------------------------
                total = df["Amount"].sum()


                # -----------------------------
                # Display table
                # -----------------------------
                st.subheader("📊 Expense Report")

                st.dataframe(
                    df,
                    use_container_width=True
                )


                st.success(
                    f"💰 Total Expense: ₹{total}"
                )


                # -----------------------------
                # Create CSV
                # -----------------------------
                csv = df.to_csv(index=False)


                # -----------------------------
                # Download CSV
                # -----------------------------
                st.download_button(
                    label="⬇️ Download Expense CSV",
                    data=csv,
                    file_name="expense_report.csv",
                    mime="text/csv"
                )


            except json.JSONDecodeError:

                st.error(
                    "❌ Gemini did not return valid JSON."
                )

                st.write("Gemini response:")
                st.code(result)


            except Exception as e:

                st.error(
                    f"❌ Something went wrong: {e}"
                )