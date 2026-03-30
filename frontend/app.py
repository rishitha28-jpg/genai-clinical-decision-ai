import streamlit as st
import requests
import datetime
import re

# ==============================
# CONFIG
# ==============================
API_URL = "https://genai-clinical-decision-ai.onrender.com/api/v1/analyze"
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
st.sidebar.info("Multi-Agent Clinical Decision System\n\nPowered by Groq + FastAPI")

if st.sidebar.button("Fever + Cough"):
    st.session_state.history.append(("fever, cough", ""))

if st.sidebar.button("Chest Pain"):
    st.session_state.history.append(("chest pain, sweating", ""))

if st.sidebar.button("🧹 Clear History"):
    st.session_state.history = []
    st.rerun()

# ==============================
# HEADER
# ==============================
st.title("🧠 Clinical Decision AI")
st.caption("AI-powered Multi-Agent Clinical Support System")
st.info("⚠️ AI-generated clinical guidance. Always consult a qualified doctor.")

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
def call_api(question: str):
    try:
        response = requests.post(
            API_URL,
            json={"question": question},
            timeout=TIMEOUT
        )

        if response.status_code == 200:
            data = response.json()
            return data.get("data", data)

        return f"⚠️ API Error: {response.status_code}"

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
# PARSER (FIXED)
# ==============================
def parse_old_response(text: str):
    sections = {"diseases": "", "explanation": "", "treatment": "", "risk": "", "advice": ""}

    current = None
    for line in text.split("\n"):
        line = line.strip()

        if "Possible Diseases" in line:
            current = "diseases"
            continue
        elif "Medical Explanation" in line:
            current = "explanation"
            continue
        elif "Treatment Plan" in line:
            current = "treatment"
            continue
        elif line.startswith("4. Risk Level") or line.startswith("Risk Level"):
            current = "risk"
            continue
        elif "Final Advice" in line:
            current = "advice"
            continue

        if current:
            sections[current] += line + "\n"

    return sections

# ==============================
# 📥 REPORT FORMATTER
# ==============================
def format_report(text):
    return f"""
CLINICAL REPORT
=========================

{text}
"""

# ==============================
# 🎯 RISK DISPLAY
# ==============================
def show_risk(risk_text: str):
    risk = risk_text.lower()

    if "emergency" in risk:
        st.error("🚨 Emergency - Immediate medical attention required")
    elif "high" in risk:
        st.error("🔴 High Risk - Urgent care needed")
    elif "moderate" in risk:
        st.warning("⚠️ Moderate Risk - Monitor closely")
    else:
        st.success("✅ Low Risk - Manage with care")

# ==============================
# RESPONSE UI (UPDATED)
# ==============================
def render_response(response):
    try:
        st.caption(f"🕒 Generated at {datetime.datetime.now().strftime('%H:%M')}")
        st.markdown("## 🧾 Quick Summary")

        text = response.get("response", "") if isinstance(response, dict) else response

        data = parse_old_response(text)

        # ✅ Risk Display
        show_risk(data["risk"])

        # =========================
        # 📊 CONFIDENCE DISPLAY
        # =========================
        confidence_match = re.search(r"Confidence:\s*(\d+)%", text)
        if confidence_match:
            confidence = int(confidence_match.group(1))
            st.progress(confidence / 100)
            st.caption(f"Confidence: {confidence}%")

        st.divider()

        if data["diseases"]:
            st.markdown("### 🦠 Possible Diseases")
            st.markdown(data["diseases"])

        if data["explanation"]:
            st.markdown("### 🧠 Medical Explanation")
            st.markdown(data["explanation"])

        if data["treatment"]:
            st.markdown("### 💊 Treatment Plan")
            st.markdown(data["treatment"])

        if data["advice"]:
            st.markdown("### 📋 Final Advice")
            st.markdown(data["advice"])

        # =========================
        # 📥 DOWNLOAD (FIXED)
        # =========================
        st.divider()
        st.markdown("### 📄 Export Report")

        report_text = format_report(text)

        st.download_button(
            label="📥 Download Clinical Report",
            data=report_text,
            file_name=f"clinical_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain",
            key=f"download_{datetime.datetime.now().timestamp()}"  # ✅ FIX
        )

    except Exception as e:
        st.error(f"Error displaying response: {str(e)}")

# ==============================
# CHAT UI (IMPROVED)
# ==============================
for q, r in st.session_state.history:
    with st.chat_message("user"):
        st.write(q)

    with st.chat_message("assistant"):
        if not r:
            with st.spinner("Analyzing..."):
                r = call_api(q)

        if isinstance(r, str) and r.startswith("⚠️"):
            st.error(r)
        else:
            render_response(r)