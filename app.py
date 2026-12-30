import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq, APIError

load_dotenv()

st.set_page_config(page_title="AI Study Assistant", page_icon="🎓")
st.title("🎓 AI Study Assistant")
st.write("Ask a question, summarize notes, or create a quiz.")

api_key = os.getenv("GROQ_API_KEY")
feature = st.sidebar.selectbox("Choose a feature", ["Ask AI", "Summary", "Quiz"])
language = st.sidebar.selectbox("Answer language", ["English", "Tamil"])
text = st.text_area("Enter your question" if feature == "Ask AI" else "Paste your notes", height=180)

if st.button("Generate"):
    if not api_key or api_key == "your_groq_api_key_here":
        st.error("Add your Groq API key to the .env file and restart the app.")
    elif not text.strip():
        st.warning("Enter a question or notes first.")
    else:
        tasks = {
            "Ask AI": "Explain the answer simply.",
            "Summary": "Summarize the notes in bullet points.",
            "Quiz": "Create 5 multiple-choice questions with answers from the notes.",
        }
        try:
            client = Groq(api_key=api_key)
            with st.spinner("Generating..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {"role": "system", "content": f"You are a study tutor. {tasks[feature]} Respond in {language}."},
                        {"role": "user", "content": text},
                    ],
                )
            st.markdown(response.choices[0].message.content or "No answer returned.")
        except APIError as error:
            st.error(f"Groq request failed: {error}")
