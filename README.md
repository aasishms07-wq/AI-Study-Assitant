# AI Study Assistant with Groq

## Quick start on Windows

1. Extract the ZIP completely.
2. Open `.env` in Notepad or VS Code and replace `your_groq_api_key_here` with your Groq API key from https://console.groq.com/keys. Save the file.
3. Double-click `start.bat`. It creates a local environment, installs packages and opens Streamlit. Internet and Python (or Anaconda) are required.
4. Open the Local URL shown in the terminal if the browser does not open automatically.

## VS Code terminal alternative

Open this folder in VS Code. In Terminal → New Terminal, run each command.

```powershell
python -m pip install groq streamlit python-dotenv
Copy-Item .env.example .env
```

Create a key at https://console.groq.com/keys and replace the placeholder in `.env` with your key. Save the file, then run

```powershell
python -m streamlit run app.py
```

Open the Local URL shown in the terminal. Choose Ask AI, Summary, or Quiz. Questions and notes are sent to Groq. Restart the app after changing the key. API limits and charges may apply.
