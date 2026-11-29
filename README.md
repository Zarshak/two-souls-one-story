# Two Souls. One Story. — Wedding Invitation

A mobile-friendly, interactive Streamlit wedding microsite with an ivory / champagne-gold visual direction, event cards, Google Calendar links, Google Maps search, couple photos, an AI wedding-wish generator, a couple quiz, and an AI wedding concierge.

## Included
- `app.py` — the complete Streamlit app
- `assets/bride.jpg`, `assets/groom.jpg`, `assets/venue.jpg` — the three uploaded reference photos
- `requirements.txt` — app dependencies
- `.streamlit/secrets.toml.example` — optional OpenAI API configuration template

## 1. Personalize before publishing
Open `app.py` and edit the clearly marked **EDIT YOUR DETAILS HERE** section:
- Replace Bride / Groom with your names
- Add Instagram profile URLs
- Confirm reception date
- Add exact venue address (or a Google Maps share URL can be added later)
- Add event timings, dress code, and optional WhatsApp number

The current reception date and all event timings are intentionally left as unannounced. Do not publish until you confirm them.

## 2. Run locally
Python 3.10 or 3.11 recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## 3. Deploy to Streamlit Community Cloud
1. Create a GitHub repository.
2. Upload the contents of this folder to the repository root.
3. Go to https://share.streamlit.io/ and deploy the repository.
4. Set the main file path to `app.py`.
5. Add an `OPENAI_API_KEY` secret if you want live AI generation (optional).

Example Streamlit secrets:

```toml
OPENAI_API_KEY = "your-api-key"
OPENAI_MODEL = "gpt-4o-mini"
```

You can add these under **App settings → Secrets** in Streamlit Community Cloud. Never commit a real API key to GitHub.

## 4. WhatsApp sharing
After deployment, copy the public Streamlit app URL and paste it into WhatsApp. The link preview will use the page title; Streamlit controls the actual preview metadata. The app is designed to work on mobile browsers.

## 5. Important notes
- AI features fall back to sample responses if no OpenAI key is configured.
- Guestbook writes to `data/guestbook.csv` on the running app. Streamlit Cloud's local filesystem is not durable storage, so use Supabase / a database before relying on it for permanent guest messages.
- The Maps button currently searches for “Pearl Avenue & Lawn 1”. Add the full address in `app.py` for accurate directions.
- The uploaded couple and venue photos are included as originals. The Ghibli-inspired illustrated versions are not included yet; image generation was unavailable during this build.
- No names, social handles, timings, reception date, or full address have been invented.
