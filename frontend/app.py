import streamlit as st
import requests
from typing import Optional
import datetime

# ==============================
# CONFIG
# ==============================
API_URL = "https://genai-clinical-decision-ai.onrender.com"
TIMEOUT = 30

st.set_page_config(
    page_title="Clinical Decision AI",
    page_icon="🧠",
    layout="wide"
)

# ==============================
# SIDEBAR
# ==============================
st.sidebar.title("⚙️ Clinical AI Settings")
st.sidebar.markdown("### System Info")
st.sidebar.info("Multi-Agent Clinical Decision System\n\nPowered by Groq + FastAPI")

# ✅ Sample inputs
st.sidebar.markdown("### 🧪 Try Examples")
if st.sidebar.button("Fever + Cough"):
    st.session_state.history.append(("fever, cough", ""))
if st.sidebar.button("Chest Pain"):
    st.session_state.history.append(("chest pain, sweating", ""))

# Clear history
if st.sidebar.button("🧹 Clear History"):
    st.session_state.history = []
    st.rerun()

# ==============================
# HEADER
# ==============================
st.title("🧠 Clinical Decision AI")
st.caption("AI-powered Multi-Agent Clinical Support System")

# ✅ Disclaimer
st.warning("⚠️ This AI provides general medical guidance only. Always consult a healthcare professional.")

# ==============================
# SESSION STATE
# ==============================
if "history" not in st.session_state:
    st.session_state.history = []

if "loading" not in st.session_state:
    st.session_state.loading = False

# ==============================
# API CALL
# ==============================
def call_api(question: str) -> Optional[str]:
    try:
        response = requests.post(
            API_URL,
            json={"question": question},
            timeout=TIMEOUT
        )

        if response.status_code == 200:
            data = response.json()

            if "data" in data and "response" in data["data"]:
                return data["data"]["response"]
            return "⚠️ Invalid response format"

        return f"⚠️ API Error: {response.status_code}"

    except requests.exceptions.Timeout:
        return "⚠️ Request timed out"
    except requests.exceptions.ConnectionError:
        return "⚠️ Backend not running"
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

# ==============================
# INPUT
# ==============================
user_input = st.chat_input("Enter patient symptoms...")

if user_input and not st.session_state.loading:
    st.session_state.loading = True

    with st.spinner("🧠 Analyzing patient data..."):
        result = call_api(user_input)

    st.session_state.history.append((user_input, result))
    st.session_state.loading = False

# ==============================
# RESPONSE PARSER
# ==============================
def parse_response(text: str):
    sections = {
        "diseases": "",
        "explanation": "",
        "treatment": "",
        "risk": "",
        "advice": ""
    }

    current = None
    for line in text.split("\n"):

        if "Possible Diseases" in line:
            current = "diseases"
            continue
        elif "Medical Explanation" in line:
            current = "explanation"
            continue
        elif "Treatment Plan" in line:
            current = "treatment"
            continue
        elif "Risk Level" in line:
            current = "risk"
            continue
        elif "Final Advice" in line:
            current = "advice"
            continue

        if current:
            sections[current] += line + "\n"

    return sections

# ==============================
# ✅ CLEAN BULLETS (FIXED)
# ==============================
def clean_bullets(text: str):
    lines = text.split("\n")
    cleaned = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # remove unwanted heading text
        if "possible diseases" in line.lower():
            continue

        cleaned.append(f"- {line}")  # cleaner markdown bullet

    return "\n".join(cleaned)

# ==============================
# RESPONSE UI
# ==============================
def render_response(response: str):
    try:
        data = parse_response(response)

        # Timestamp
        time = datetime.datetime.now().strftime("%H:%M")
        st.caption(f"🕒 Generated at {time}")

        # ======================
        # SUMMARY CARD
        # ======================
        st.markdown("## 🧾 Quick Summary")

        risk_text = data["risk"].lower()

        if "high" in risk_text or "emergency" in risk_text:
            st.error("🚨 High Risk - Immediate medical attention required")
        elif "moderate" in risk_text:
            st.warning("⚠️ Moderate Risk - Monitor closely")
        else:
            st.success("✅ Low Risk - Manage with care")

        st.divider()

        # ======================
        # SECTIONS
        # ======================
        if data["diseases"]:
            st.markdown("### 🦠 Possible Diseases")
            st.markdown(clean_bullets(data["diseases"]))

        if data["explanation"]:
            st.markdown("### 🧠 Medical Explanation")
            st.write(data["explanation"])

        if data["treatment"]:
            st.markdown("### 💊 Treatment Plan")
            st.write(data["treatment"])

        if data["risk"]:
            st.markdown("### 🚨 Risk Level")

            if "high" in risk_text or "emergency" in risk_text:
                st.error(data["risk"])
            elif "moderate" in risk_text:
                st.warning(data["risk"])
            else:
                st.success(data["risk"])

        if data["advice"]:
            st.markdown("### 📋 Final Advice")
            st.write(data["advice"])

        # Download button
        st.download_button(
            label="📥 Download Report",
            data=response,
            file_name="clinical_report.txt"
        )

        # UX spacing
        st.markdown("<br>", unsafe_allow_html=True)

    except Exception:
        st.write(response)

# ==============================
# CHAT RENDER
# ==============================
for q, r in st.session_state.history:
    with st.chat_message("user"):
        st.write(q)

    with st.chat_message("assistant"):
        if not r:
            r = call_api(q)

        if r.startswith("⚠️"):
            st.error(r)
        else:
            render_response(r)