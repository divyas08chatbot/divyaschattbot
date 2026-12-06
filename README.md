# Gemini Chatbot (Streamlit)

## Run locally
1. Get a free API key: https://aistudio.google.com/apikey
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your key
   (or just type the key in the app sidebar).
4. Run:
   ```
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Unzip, create a new GitHub repo, and push these files (do NOT push `secrets.toml`).
2. Go to https://share.streamlit.io and click **Create app**.
3. Select your repo, branch `main`, and main file `app.py`.
4. Open **Advanced settings → Secrets** and add:
   ```
   GEMINI_API_KEY = "your-api-key-here"
   ```
5. Click **Deploy**.
