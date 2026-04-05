import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import time
import random

st.set_page_config(page_title="AI Chemical System", layout="wide")

# 🌗 THEME TOGGLE
theme = st.toggle("🌗 Dark Mode", value=True)

if theme:
    bg = "radial-gradient(circle at top, #020617, #000000)"
    text = "white"
else:
    bg = "linear-gradient(135deg, #f1f5f9, #e2e8f0)"
    text = "black"

# 🎬 LOADING
with st.spinner("🚀 Starting AI System..."):
    time.sleep(1)

# 🌌 RESPONSIVE UI
st.markdown(f"""
<style>
.stApp {{
    background: {bg};
    color: {text};
    font-family: 'Segoe UI';
}}

.block-container {{
    max-width: 900px;
    margin: auto;
    padding: 15px;
}}

.glass {{
    background: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 20px;
    backdrop-filter: blur(15px);
    margin-bottom: 15px;
}}

.neon {{
    color: #22d3ee;
    text-shadow: 0 0 15px #22d3ee;
}}

.stButton>button {{
    width: 100%;
    border-radius: 12px;
    padding: 10px;
    background: linear-gradient(90deg, #06b6d4, #3b82f6);
    color: white;
}}

@media (max-width: 768px) {{
    .block-container {{
        padding: 10px;
    }}
}}
</style>
""", unsafe_allow_html=True)

# 🔊 SOUND
def sound():
    st.markdown("""
    <audio autoplay>
    <source src="https://www.soundjay.com/button/beep-07.wav">
    </audio>
    """, unsafe_allow_html=True)

# 🧪 DATABASE
if "chemicals" not in st.session_state:
    st.session_state.chemicals = [
        {"name": "HCl", "type": "Acid", "risk": "MEDIUM", "expired": False},
        {"name": "Ethanol", "type": "Flammable", "risk": "HIGH", "expired": False},
    ]

# 🎯 TITLE
st.markdown("<h1 class='neon'>🧪 AI Chemical Safety</h1>", unsafe_allow_html=True)

# 📡 LIVE SENSOR DATA (FAKE BUT COOL)
st.subheader("📡 Live Lab Conditions")

temp = random.randint(20, 40)
gas = random.randint(0, 100)
humidity = random.randint(30, 80)

col1, col2, col3 = st.columns(3)
col1.metric("🌡️ Temp", f"{temp} °C")
col2.metric("🧪 Gas Level", f"{gas}%")
col3.metric("💧 Humidity", f"{humidity}%")

if temp > 35 or gas > 70:
    sound()
    st.error("⚠️ Unsafe Environmental Conditions!")

st.divider()

# 🎙️ VOICE
st.subheader("🎙️ Voice Assistant")
audio = st.audio_input("Speak")
if audio:
    st.success("AI: Monitoring conditions and ensuring safety.")

# 🤖 AI CHAT
query = st.text_input("Ask AI")

if query:
    if "acid" in query.lower():
        st.success("AI: Store acids separately from bases.")
    elif "flammable" in query.lower():
        st.success("AI: Keep away from heat sources.")
    else:
        st.info("AI: Follow safety guidelines.")

st.divider()

# ➕ ADD CHEMICAL
st.subheader("➕ Add Chemical")

colA, colB = st.columns(2)
name = colA.text_input("Name")
type_ = colB.selectbox("Type", ["Acid", "Base", "Flammable", "Oxidizer", "Toxic"])
expiry = st.date_input("Expiry")

def risk(t):
    return "HIGH" if t in ["Flammable", "Toxic"] else "MEDIUM"

def danger(t):
    for c in st.session_state.chemicals:
        if (c["type"]=="Acid" and t=="Base") or \
           (c["type"]=="Base" and t=="Acid") or \
           (c["type"]=="Flammable" and t=="Oxidizer"):
            return True
    return False

if st.button("🚀 Add"):
    if name:
        exp = expiry < datetime.today().date()
        r = risk(type_)
        d = danger(type_)

        st.session_state.chemicals.append({
            "name": name,
            "type": type_,
            "risk": r,
            "expired": exp
        })

        if d:
            sound()
            st.error("⚠️ Dangerous Mix!")

        if exp:
            sound()
            st.warning("⚠️ Expired!")

        st.success("✅ Added")

# 📦 INVENTORY
st.subheader("📦 Inventory")
df = pd.DataFrame(st.session_state.chemicals)
st.dataframe(df, use_container_width=True)

# 📊 ANIMATED CHART
st.subheader("📊 Risk Analysis")
if not df.empty:
    fig = px.bar(df["risk"].value_counts(), title="Risk Levels")
    st.plotly_chart(fig, use_container_width=True)

# ⚡ FOOTER
st.markdown("""
<p style='text-align:center; color:#22d3ee'>
⚡ Voice AI • Live Sensors • Smart Safety • Sustainable Labs ⚡
</p>
""", unsafe_allow_html=True)