# Email Reply Generator (V1.0)

A minimal Streamlit app that uses a local Ollama LLM to generate professional email replies.

## Features
- Input received email and your reply goal
- Customize Ollama model, temperature, and max tokens
- Generates a professional reply using Ollama's HTTP API
- Download the generated reply as a .txt file

## Requirements
- Python 3.8+
- Ollama running locally (`ollama serve`)
- Model pulled (e.g., `ollama pull gemma3:4b`)

## Usage
1. Start Ollama locally
2. Run the app:
   ```
   streamlit run app.py
   ```
3. Fill in the fields and generate your reply

## Notes
- This app is LOCAL ONLY and will not work on Streamlit Community Cloud.
- See docs/ollama_documentation.md and docs/streamlit_documentation.md for details.
