# 🏠 Mortgage Rate RAG System
![alt text](image.png)

A small **hobby / learning project** built to understand and practice **Retrieval-Augmented Generation (RAG)** using **LangChain**, **Vector Databases**, and **Streamlit**.

This application allows users to input public URLs (such as Freddie Mac or FRED) and ask natural language questions like:

> **“What was the 30-year fixed mortgage rate along with the date?”**

The system retrieves relevant information from the provided sources and generates **grounded answers** using an LLM, along with source links.

---

## 🚀 Motivation

This project was created purely as a **hands-on learning exercise** to:

- Understand how **RAG pipelines work end-to-end**
- Learn modern **LangChain Runnable APIs**
- Work with **vector databases (ChromaDB)**
- Build a simple but functional **Streamlit UI**
- Improve overall **agentic AI development skills**

⚠️ This is **not a production system** — it is a personal hobby project meant for experimentation and learning.

---

## 🧠 How It Works (RAG Flow)

1. User provides one or more URLs via the Streamlit sidebar
2. The system:
   - Loads webpage content
   - Splits text into manageable chunks
   - Generates embeddings for each chunk
   - Stores them in a Chroma vector database
3. When a question is asked:
   - Relevant chunks are retrieved using semantic search
   - The LLM is prompted to answer **only using retrieved context**
   - The answer and its sources are displayed

This ensures the output is **context-aware and less prone to hallucination**.

---

## 🧩 Tech Stack

- **Python**
- **LangChain**
- **ChromaDB** (Vector Store)
- **HuggingFace Sentence Transformers**
- **Groq LLM (ChatGroq)**
- **Streamlit**
- **UnstructuredURLLoader**

---

## 📁 Project Structure

.
├── main.py # Streamlit UI
├── rag_pipeline.py # RAG logic (ingestion, retrieval, generation)
├── resources/
│ └── vectorstore/ # Persistent ChromaDB storage
├── .env # API keys (ignored in Git)
├── requirements.txt
└── README.md

-----------------

🔑 Getting a Free Groq API Key

This project uses Groq’s LLM API (via ChatGroq) to generate answers.
Groq currently provides free API access with generous limits.

Step 1️⃣ Create a Groq Account

Go to 👉 https://console.groq.com

Sign up using:

Google account or

Email & password

Step 2️⃣ Generate an API Key

After logging in, open the Groq Console

Navigate to API Keys

Click Create API Key

Copy the generated key (you won’t see it again)

Step 3️⃣ Add API Key to .env File

Create a .env file in the project root:

GROQ_API_KEY=your_groq_api_key_here


⚠️ Important:
Never commit your .env file to GitHub. Add it to .gitignore.

Step 4️⃣ Verify Groq Integration (Optional)

Run the app and ask a question after processing URLs.
If the LLM responds correctly, your Groq setup is working.

ℹ️ Notes on Groq Free Tier

No credit card required

Extremely fast inference

Suitable for learning and prototyping

Rate limits may apply for heavy usage



## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/mortgage-rate-rag.git
cd mortgage-rate-rag
2️⃣ Create Virtual Environment (Recommended)
bash
Copy code
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Configure Environment Variables
Create a .env file in the root directory:

env
Copy code
GROQ_API_KEY=your_groq_api_key_here
▶️ Run the Application
bash
Copy code
streamlit run app.py
Open in browser:

arduino
Copy code
http://localhost:8501
🔗 Example URLs to Test
https://www.freddiemac.com/pmms

https://fred.stlouisfed.org/series/MORTGAGE30US

💡 Key Learnings from This Project
🔹 Retrieval-Augmented Generation (RAG)
Clear separation between retrieval and generation

Reduced hallucinations by constraining the LLM to context

🔹 LangChain (Modern API Usage)
Worked with Runnable interfaces

Used .invoke() instead of deprecated APIs

Clean chaining of Prompt → LLM → Output Parser

🔹 Vector Databases
Understanding embeddings and semantic search

Chunking strategies and trade-offs

Persistent vector storage using ChromaDB

🔹 Prompt Engineering
Forcing answers to rely only on retrieved context

Safe fallback when information is missing

🔹 Streamlit UI
Rapid prototyping for AI applications

Real-time ingestion status updates

Displaying citations for transparency

⚠️ Limitations
Not optimized for large-scale crawling

No authentication or multi-user support

No automatic refresh or scheduling

Designed only for learning and experimentation

🔮 Possible Future Improvements
Streaming LLM responses

Highlighting exact text used for answers

Scheduled data refresh

FastAPI backend with Streamlit frontend

Multi-agent workflows for richer reasoning

📌 Disclaimer
This is a personal learning / hobby project created to explore modern AI tooling and RAG architectures.

Data is sourced from publicly available websites, and results depend on the freshness and structure of those pages.

🙌 Acknowledgements
LangChain

ChromaDB

HuggingFace

Streamlit

Groq

⭐ Feel free to fork, experiment, and improve this project if you’re also learning RAG!