import os
import random
import html
from datetime import date, datetime, time, timedelta
from pathlib import Path
from urllib.parse import quote

import streamlit as st

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

st.set_page_config(
    page_title="Two Souls. One Story.",
    page_icon="♡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------------- EDIT YOUR DETAILS HERE -------------------------
COUPLE_TITLE = "Bride ♡ Groom"  # Replace with your names, e.g. "Aarav ♡ Meera"
BRIDE_NAME = "Bride"
GROOM_NAME = "Groom"
BRIDE_INSTAGRAM = ""            # e.g. https://instagram.com/your_handle
GROOM_INSTAGRAM = ""
WEDDING_DATE = date(2027, 3, 27)
MEHENDI_DATE = date(2027, 3, 26)
RECEPTION_DATE = None            # Set to date(2027, 3, 27) when confirmed
MEHENDI_VENUE = "At our residence"
MAIN_VENUE = "Pearl Avenue & Lawn 1"
VENUE_ADDRESS = ""               # Add complete postal address for accurate directions
MEHENDI_TIME = "Time to be announced"
WEDDING_TIME = "Time to be announced"
RECEPTION_TIME = "Time to be announced"
DRESS_CODE = "Festive elegance"
WHATSAPP_NUMBER = ""             # International format, digits only; optional
# -------------------------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@300;400;500;600&display=swap');
:root { --ivory:#fbf8f1; --paper:#fffdf8; --gold:#b08b50; --gold2:#d8c39a; --ink:#39342e; --muted:#81786b; --red:#9b3e3b; }
html, body, [data-testid="stAppViewContainer"] { background:var(--ivory); color:var(--ink); }
[data-testid="stHeader"] { background:rgba(251,248,241,.9); }
.block-container { max-width:1120px; padding-top:1.2rem; padding-bottom:4rem; }
h1,h2,h3,.serif { font-family:'Cormorant Garamond',serif !important; color:var(--ink); }
p,div,span,label,button { font-family:'DM Sans',sans-serif; }
.hero { text-align:center; padding:4.2rem 1rem 3rem; border:1px solid var(--gold2); background:linear-gradient(135deg,#fffdf8,#f6efe2); border-radius:4px; position:relative; }
.eyebrow { letter-spacing:.25em; text-transform:uppercase; font-size:.72rem; color:var(--gold); }
.hero h1 { font-size:clamp(3rem,8vw,6.2rem); line-height:.95; margin:.9rem 0; font-weight:500; }
.hero .sub { font-family:'Cormorant Garamond',serif; font-size:1.5rem; font-style:italic; color:#766b5d; }
.ornament { color:var(--red); font-size:1.4rem; letter-spacing:.5rem; margin:1.2rem 0; }
.section-kicker { color:var(--gold); text-transform:uppercase; letter-spacing:.2em; font-size:.72rem; margin-bottom:.2rem; }
.section-title { font-size:2.5rem; margin:.1rem 0 1rem; }
.event-card { background:var(--paper); border:1px solid #e5d8c2; padding:1.5rem; border-radius:4px; min-height:245px; }
.event-number { color:var(--gold); letter-spacing:.18em; font-size:.72rem; }
.event-card h3 { font-size:2rem; margin:.4rem 0; }
.event-date { color:var(--red); font-size:.9rem; letter-spacing:.08em; text-transform:uppercase; }
.small-muted { color:var(--muted); font-size:.9rem; }
.gold-rule { border:0; border-top:1px solid #dfcfb2; margin:2.4rem 0; }
.photo-frame img { border:5px solid #fffdf8; outline:1px solid #ddcba9; }
.quote { font-family:'Cormorant Garamond',serif; font-size:1.55rem; font-style:italic; text-align:center; color:#746653; padding:1rem; }
.stButton>button, .stLinkButton>a { border-radius:2px !important; border:1px solid var(--gold) !important; background:#fffdf8 !important; color:#6b5330 !important; letter-spacing:.08em; }
.stButton>button:hover { background:#f4ead8 !important; border-color:var(--red) !important; }
div[data-testid="stExpander"] { border:1px solid #e5d8c2; background:#fffdf8; border-radius:3px; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

def pretty_date(d):
    return d.strftime("%A, %d %B %Y") if d else "Date to be announced"

def maps_url():
    query = VENUE_ADDRESS or MAIN_VENUE
    return "https://www.google.com/maps/search/?api=1&query=" + quote(query)

def calendar_link(title, event_date, venue, event_time=""):
    if not event_date:
        return None
    start = datetime.combine(event_date, time(12, 0))
    end = start + timedelta(hours=4)
    stamp = lambda dt: dt.strftime("%Y%m%dT%H%M%S")
    from urllib.parse import quote
    return ("https://calendar.google.com/calendar/render?action=TEMPLATE"
            f"&text={quote(title)}&dates={stamp(start)}/{stamp(end)}"
            f"&details={quote('We would love to celebrate with you.')}"
            f"&location={quote(venue)}")

def ai_text(prompt, system_instruction):
    """Uses OpenAI if OPENAI_API_KEY is configured; otherwise a graceful demo response."""
    key = os.getenv("OPENAI_API_KEY", "")
    if not key:
        try:
            key = st.secrets.get("OPENAI_API_KEY", "")
        except Exception:
            key = ""
    if key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=key)
            response = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", st.secrets.get("OPENAI_MODEL", "gpt-4o-mini")),
                messages=[
                    {"role": "system", "content": system_instruction},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.85,
            )
            return response.choices[0].message.content.strip()
        except Exception as exc:
            return f"AI connection issue: {exc}. You can still enjoy the sample below."
    return None

# Top navigation
st.markdown('<div class="eyebrow" style="text-align:center">A CELEBRATION OF TWO CREATIVE MINDS</div>', unsafe_allow_html=True)
nav = st.columns(5)
for col, label in zip(nav, ["THE STORY", "CELEBRATIONS", "THE COUPLE", "LOVE.EXE", "GUESTBOOK"]):
    with col:
        st.markdown(f'<div style="text-align:center;font-size:.68rem;letter-spacing:.12em;color:#8b7859">{label}</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="hero">
  <div class="eyebrow">YOU ARE CORDIALLY INVITED</div>
  <div class="ornament">✧ &nbsp; ♡ &nbsp; ✧</div>
  <h1>Two Souls.<br>One Story.</h1>
  <div class="sub">A wedding experience crafted with love.</div>
  <div style="margin-top:1.5rem;font-family:'Cormorant Garamond',serif;font-size:1.65rem">{html.escape(COUPLE_TITLE)}</div>
  <div class="ornament">— ✦ —</div>
  <div class="eyebrow">27 MARCH 2027 · SAVE THE DATE</div>
</div>
""", unsafe_allow_html=True)

st.write("")
left, right = st.columns([1.15, .85], gap="large")
with left:
    st.markdown('<div class="section-kicker">01 · THE OPENING EXPERIENCE</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">A little note from us</div>', unsafe_allow_html=True)
    st.markdown("""
    We’re bringing our favourite people together for the beginning of our
    forever. Your presence, blessings and happy dance moves will make the
    celebrations complete.
    """)
    if st.button("♡  ENTER OUR STORY", use_container_width=True):
        st.session_state["entered"] = True
    if st.session_state.get("entered"):
        st.success("You’re in! Let the celebrations begin.")
    st.markdown('<div class="quote">“Some stories are written. Ours is designed, debugged, and filled with love.”</div>', unsafe_allow_html=True)
with right:
    venue_img = ASSETS / "venue.jpg"
    if venue_img.exists():
        st.image(str(venue_img), use_container_width=True, caption="A place where beautiful memories will begin")

st.markdown('<hr class="gold-rule">', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">02 · THE CELEBRATIONS</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Three moments. One beautiful beginning.</div>', unsafe_allow_html=True)

cards = st.columns(3, gap="medium")
events = [
    ("01", "Mehendi", pretty_date(MEHENDI_DATE), MEHENDI_VENUE, MEHENDI_TIME, MEHENDI_DATE),
    ("02", "Wedding Day", pretty_date(WEDDING_DATE), MAIN_VENUE, WEDDING_TIME, WEDDING_DATE),
    ("03", "Reception", pretty_date(RECEPTION_DATE), MAIN_VENUE, RECEPTION_TIME, RECEPTION_DATE),
]
for col, (num, name, dt, venue, timing, evdate) in zip(cards, events):
    with col:
        st.markdown(f"""
        <div class="event-card">
          <div class="event-number">{num} · THE CELEBRATION</div>
          <h3>{name}</h3>
          <div class="event-date">{dt}</div>
          <p style="margin-top:1rem;margin-bottom:.3rem"><b>{html.escape(venue)}</b></p>
          <div class="small-muted">{html.escape(timing)}</div>
        </div>
        """, unsafe_allow_html=True)
        if evdate:
            link = calendar_link(f"{name} · {COUPLE_TITLE}", evdate, venue, timing)
            st.link_button("ADD TO GOOGLE CALENDAR", link, use_container_width=True)

st.markdown('<hr class="gold-rule">', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">03 · FIND THE CELEBRATION</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">We saved you a seat.</div>', unsafe_allow_html=True)
map_col, info_col = st.columns([1,1], gap="large")
with map_col:
    st.markdown(f"**{MAIN_VENUE}**")
    st.write(VENUE_ADDRESS or "Venue address will be added soon.")
    st.link_button("OPEN DIRECTIONS IN GOOGLE MAPS ↗", maps_url(), use_container_width=True)
    st.caption("The map link currently searches the venue name. Add the complete address in app.py for precise directions.")
with info_col:
    st.markdown("**A few helpful details**")
    st.write(f"**Dress code:** {DRESS_CODE}")
    st.write("**Wedding date:** " + pretty_date(WEDDING_DATE))
    st.write("**Reception:** " + pretty_date(RECEPTION_DATE))
    st.write("Timings and additional guest information will be updated here.")

st.markdown('<hr class="gold-rule">', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">04 · MEET THE CREATORS</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">The people behind the plot.</div>', unsafe_allow_html=True)
p1, p2 = st.columns(2, gap="large")
with p1:
    img = ASSETS / "bride.jpg"
    if img.exists():
        st.image(str(img), use_container_width=True)
    st.markdown(f"### {BRIDE_NAME}")
    st.write("The heart, the sparkle, and the bride.")
    if BRIDE_INSTAGRAM:
        st.link_button("FOLLOW ON INSTAGRAM ↗", BRIDE_INSTAGRAM)
with p2:
    img = ASSETS / "groom.jpg"
    if img.exists():
        st.image(str(img), use_container_width=True)
    st.markdown(f"### {GROOM_NAME}")
    st.write("The ideas, the pixels, and the groom.")
    if GROOM_INSTAGRAM:
        st.link_button("FOLLOW ON INSTAGRAM ↗", GROOM_INSTAGRAM)
st.markdown('<div class="quote">Developer × Designer<br><span style="font-size:1rem;font-style:normal">One builds the logic. One designs the magic. Together, they make it work.</span></div>', unsafe_allow_html=True)

st.markdown('<hr class="gold-rule">', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">05 · THE GENAI SURPRISE</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">A little LOVE.exe magic.</div>', unsafe_allow_html=True)
tab1, tab2, tab3 = st.tabs(["AI WEDDING WISH", "MEET THE COUPLE QUIZ", "AI WEDDING CONCIERGE"])

with tab1:
    st.write("Leave a few words for the couple. Turn them into a keepsake-worthy wish.")
    guest_name = st.text_input("Your name", key="wish_name")
    raw_wish = st.text_area("A memory, a blessing, or a few words", key="wish_input", height=100)
    if st.button("GENERATE MY WISH ✧", key="make_wish"):
        if not raw_wish.strip():
            st.warning("Add a few words first.")
        else:
            result = ai_text(raw_wish, "Turn the guest's words into a warm, personal wedding blessing or short poem. Keep it under 90 words. Do not invent personal facts.")
            if not result:
                result = f"May your days be full of little adventures, patient understanding, joyful surprises and a love that keeps choosing each other. With love, {guest_name or 'A friend'}."
            st.markdown("**Your wedding wish**")
            st.info(result)
            if st.button("SAVE THIS WISH TO GUESTBOOK", key="save_wish"):
                import csv
                file = DATA / "guestbook.csv"
                new_file = not file.exists()
                with file.open("a", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    if new_file:
                        writer.writerow(["timestamp", "guest_name", "wish"])
                    writer.writerow([datetime.now().isoformat(timespec="seconds"), guest_name, result])
                st.success("Wish saved on this app instance.")

with tab2:
    st.write("A tiny compatibility test for the guests who know you best.")
    questions = [
        ("Who is the data scientist?", ["Bride", "Groom", "Both", "The wedding planner"]),
        ("Who designs the experience?", ["Bride", "Groom", "Both", "The guests"]),
        ("Who is more likely to debug the wedding?", ["Bride", "Groom", "Both at 2 AM", "Nobody — it's flawless"]),
    ]
    answers = []
    for i, (q, opts) in enumerate(questions):
        answers.append(st.radio(q, opts, key=f"quiz_{i}", horizontal=True))
    if st.button("REVEAL THE COUPLE ENERGY"):
        st.balloons()
        st.success("Correct answer: the best team is always BOTH. Different superpowers, one shared story. ♡")

with tab3:
    st.write("Ask a question about the celebrations. The concierge uses the details configured in this project.")
    question = st.text_input("Ask us anything", placeholder="Where is the wedding?")
    if st.button("ASK THE CONCIERGE"):
        facts = (f"Couple: {COUPLE_TITLE}. Mehendi: {pretty_date(MEHENDI_DATE)} at {MEHENDI_VENUE}, {MEHENDI_TIME}. "
                 f"Wedding: {pretty_date(WEDDING_DATE)} at {MAIN_VENUE}, {WEDDING_TIME}. "
                 f"Reception: {pretty_date(RECEPTION_DATE)} at {MAIN_VENUE}, {RECEPTION_TIME}. "
                 f"Address: {VENUE_ADDRESS or 'not provided yet'}. Dress code: {DRESS_CODE}.")
        response = ai_text(question + "\n\nWedding facts:\n" + facts,
                           "You are a friendly wedding concierge. Answer only from the supplied facts. If a detail is missing, say it has not been announced yet. Keep answers concise.")
        if not response:
            q = question.lower()
            if "mehendi" in q or "mehndi" in q:
                response = f"Mehendi is on {pretty_date(MEHENDI_DATE)} at {MEHENDI_VENUE}. Timing: {MEHENDI_TIME}."
            elif "reception" in q:
                response = f"Reception date: {pretty_date(RECEPTION_DATE)}. Venue: {MAIN_VENUE}. Timing: {RECEPTION_TIME}."
            elif "dress" in q:
                response = f"The suggested dress code is {DRESS_CODE}."
            elif "where" in q or "venue" in q or "map" in q:
                response = f"The wedding and reception venue is {MAIN_VENUE}. " + (VENUE_ADDRESS if VENUE_ADDRESS else "The full address has not been added yet.")
            elif "when" in q or "date" in q or "time" in q:
                response = f"Wedding: {pretty_date(WEDDING_DATE)}. Reception: {pretty_date(RECEPTION_DATE)}. Timings are yet to be announced."
            else:
                response = "I can help with the Mehendi, wedding date, reception, venue and dress code. If something isn't announced yet, we'll say so."
        st.info(response)

st.markdown('<hr class="gold-rule">', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">A NOTE FOR OUR FAVOURITE PEOPLE</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title" style="text-align:center">Your presence is our present.</div>', unsafe_allow_html=True)
st.markdown('<div class="quote">With love, and a little bit of code. ♡</div>', unsafe_allow_html=True)
if WHATSAPP_NUMBER:
    msg = f"You're invited to celebrate {COUPLE_TITLE}! Open our wedding story: "
    st.link_button("SHARE INVITATION ON WHATSAPP", "https://wa.me/?text=" + quote(msg), use_container_width=True)
else:
    st.caption("To enable a WhatsApp share shortcut, add your WhatsApp number or share this app URL directly from your browser.")

st.caption("Made with love · Two Souls. One Story. · Update event details in app.py before publishing.")
