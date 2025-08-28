📄 AI Resume Analyzer
An intelligent, locally-run resume analysis tool powered by Ollama and LLMs (like Llama3, Mistral, Gemma) that evaluates your resume against a job description and provides actionable feedback. 
![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-black?logo=ollama&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue)

---

## ✨ Features

- 🔍 **Smart Resume Analysis**: Compare your resume to any job description.
- 💬 **Actionable Feedback**: Get tailored suggestions for improvement.
- 📊 **Structured Output**: Includes rating, strengths, improvements, keyword optimization, and ATS score.
- 🧾 **Supports PDF & TXT Resumes**: Extract text from PDFs using `pdfplumber`.
- 💾 **Downloadable Report**: Save the analysis as a Markdown file.
- 🖥️ **Local LLM Inference**: Powered by Ollama — no data leaves your machine.
- 🛠️ **Multiple Model Support**: Works with `llama3`, `mistral`, `gemma:2b`, `neural-chat`, and more.

---

## 🚀 How It Works

1. Upload your resume (PDF or TXT).
2. Paste the job description you're applying to.
3. Click "Analyze Resume".
4. The app sends both texts to a local LLM via Ollama.
5. You receive structured feedback on:
   - Resume rating
   - Key strengths
   - Areas for improvement
   - Missing/overused keywords
   - ATS compatibility

---

## 🛠️ Prerequisites

Before running the app, ensure you have:

- [Python 3.9+](https://www.python.org/downloads/)
- [Ollama](https://ollama.com/download) installed and running
- A language model pulled (e.g., `llama3`, `mistral`, `gemma:2b`)

### Install Ollama & Pull a Model

```bash
# Start Ollama server
ollama serve

# In another terminal
ollama pull llama3
# or
ollama pull mistral
# or
ollama pull gemma:2b
-------------------
📁 Project Structure
ai-resume-analyzer/
│
├── app.py               # Main Streamlit application
├── README.md            # This file
├── requirements.txt     # Python dependencies
└── data/                # (Optional) Sample resumes/job descriptions  

Install dependencies:
pip install streamlit requests pdfplumber
💡 Tip: You can also use pip install -r requirements.txt if you create one.

▶️ Run the App
streamlit run app.py
Then open the app in your browser (usually at http://localhost:8501). 

    ⚠️ Make sure ollama serve is running in the background! 
     
   Developed by Murk Channa — IT student and Python developer building GenAI solutions to solve recruitment challenges for students and recruiters.

---         

