# 🧠 LLM Council

**LLM Council** is a multi-model AI decision engine that emphasizes correctness, accountability, and judgment over single-model responses.

Instead of relying on one large language model, LLM Council orchestrates multiple specialized LLMs that intentionally disagree, critique, and stress-test a problem before a final decision is made by a dedicated **Chairman LLM**.

This architecture is designed for **high-stakes reasoning**, where being wrong is costly.

---

## 🚀 Key Features

- 🧩 **Multi-Model Reasoning**
  - Analyst → logic, assumptions, edge cases
  - Researcher → factual grounding & best practices
  - Engineer → feasibility & implementation
  - Critic → risks, contradictions, failure modes

- 👨‍⚖️ **Chairman LLM**
  - Synthesizes arguments
  - Rejects weak claims
  - Makes the final decision (no averaging)

- 🔴 **Live Streaming Output**
  - Watch the decision form in real time

- 🗂️ **Persistent Memory**
  - All council deliberations are stored in a database

- 🔍 **Auditable & Observable**
  - Every decision is traceable and reviewable

- 🖥️ **Streamlit Frontend**
  - Simple, fast, and Python-native UI

---

## 🏗️ Architecture Overview

User (Streamlit UI)
↓
LLM Council Engine
↓
Analyst | Researcher | Engineer | Critic
↓
LLM-Generated Knowledge Corpus
↓
Chairman LLM (Streaming Output)
↓
SQLite Database (Audit Log)

yaml
Copy code

---

## 🧰 Tech Stack

- **Frontend**: Streamlit  
- **Backend**: Python  
- **LLMs**: ChatGPT, Claude, Groq, Gemini  
- **Framework**: LangChain  
- **Database**: SQLite (easily swappable with PostgreSQL)  

---

## 📁 Project Structure

llm_council_streamlit/
├── app.py # Streamlit UI
├── council.py # Council orchestration
├── chairman.py # Chairman logic (streaming)
├── llms.py # LLM configurations
├── prompts.py # Prompt templates
├── db.py # Database models
├── observability.py # Logging & tracing
├── requirements.txt
└── .env

yaml
Copy code

---

## ⚙️ Setup & Run

### 1️⃣ Clone the repository

```bash
git clone 
cd llm-council
2️⃣ Create a virtual environment
bash
Copy code
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Add environment variables
Create a .env file:

env
Copy code
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
GROQ_API_KEY=your_key
GOOGLE_API_KEY=your_key
5️⃣ Run the app
bash
Copy code
streamlit run app.py
Open your browser at:

arduino
Copy code
http://localhost:8501