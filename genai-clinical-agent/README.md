#  GenAI Clinical Decision Support System

A **Multi-Agent AI Clinical Decision Support System** built using **FastAPI, Groq LLM, and Streamlit**, designed to analyze patient symptoms and provide intelligent disease prediction, risk assessment, and treatment guidance.

---

##  Overview

This project implements a **multi-agent AI architecture** where specialized agents collaborate to simulate real-world clinical reasoning.

Each agent focuses on a specific task, and their outputs are combined to generate a structured, medically relevant response.

---

##  Architecture

User Input  
   ↓  
Diagnosis Agent → Research Agent → Treatment Agent → Risk Agent  
   ↓  
Decision Agent (Final Output)

---

##  Agents

- **Diagnosis Agent** → Identifies possible diseases  
- **Research Agent** → Explains medical reasoning  
- **Treatment Agent** → Suggests safe treatments  
- **Risk Agent** → Evaluates severity  
- **Decision Agent** → Combines all outputs  

---

##  Tech Stack

- **Backend:** FastAPI  
- **Frontend:** Streamlit  
- **LLM Provider:** Groq (LLaMA 3)  
- **Language:** Python  
- **Architecture:** Multi-Agent AI System  

---

##  Features

- Multi-agent reasoning pipeline  
- Fast AI responses using Groq  
- Structured clinical output  
- Risk classification (Low / Moderate / High / Emergency)  
- Chat-based UI  
- Downloadable reports  
- Medical safety disclaimer  

---

## 🖥️ Project Structure

genai-clinical-agent/

│  
├── backend/  
│   ├── api/  
│   ├── agents/  
│   ├── services/  
│   ├── core/  
│   └── utils/  
│  
├── frontend/  
│   └── app.py  
│  
├── .env  
├── requirements.txt  
└── run.py  

---

##  Installation

### 1. Clone repository

git clone https://github.com/YOUR_USERNAME/genai-clinical-decision-ai.git  
cd genai-clinical-decision-ai  

---

### 2. Create virtual environment

python -m venv venv  
venv\Scripts\activate  

---

### 3. Install dependencies

pip install -r requirements.txt  

---

### 4. Setup environment variables

Create `.env` file:

GROQ_API_KEY=your_api_key_here  

---

## ▶️ Running the Application

### Start Backend

python run.py  

API runs at:  
http://127.0.0.1:8000  

---

### Start Frontend

cd frontend  
streamlit run app.py  

---

##  Example Input

Patient has fever, cough, and headache for 3 days  

---

##  Example Output

- Possible Diseases  
- Medical Explanation  
- Treatment Plan  
- Risk Level  
- Final Advice  

---

##  Disclaimer

This AI provides **general medical guidance only**.  
It is **not a substitute for professional medical advice**.

Always consult a qualified healthcare provider.

---

## 🎯 Use Cases

- Clinical decision support systems  
- AI healthcare assistants  
- Multi-agent AI demonstrations  
- GenAI portfolio projects  

