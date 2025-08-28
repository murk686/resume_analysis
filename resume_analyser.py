import streamlit as st
import requests
import json
import time
from io import StringIO
import pdfplumber  # For PDF resume parsing

st.set_page_config(layout="wide")
st.title("📄 AI Resume Analyzer")
st.caption("Powered by Ollama - Get tailored resume improvement suggestions")

# Initialize Ollama connection
if "ollama_ready" not in st.session_state:
    st.session_state.ollama_ready = False
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            st.session_state.ollama_ready = True
    except:
        pass

# Sidebar for Ollama status
with st.sidebar:
    st.header("Ollama Status")
    if st.session_state.ollama_ready:
        st.success("✅ Ollama connected")
        st.selectbox("Select Model", ["gemma:2b","llama3", "mistral", "neural-chat"], key="model")
    else:
        st.error("Ollama not detected")
        st.markdown("""
        Run this first:
        ```bash
        ollama serve
        ```
        Then pull a model:
        ```bash
        ollama pull llama3
        ```
        """)

# Main analysis function
def analyze_resume(resume_text, job_desc):
    prompt = f"""
    Analyze this resume against the job description and provide specific improvement suggestions:

    Job Description:
    {job_desc}

    Resume:
    {resume_text}

    Provide output in this exact format:
    
    ### Resume Rating: X/10
    ### Key Strengths:
    - Strength 1
    - Strength 2
    
    ### Improvement Areas:
    - Area 1 (specific suggestion)
    - Area 2 (specific suggestion)
    
    ### Keyword Optimization:
    - Missing: keyword1, keyword2
    - Overused: word1, word2
    
    ### ATS Compatibility Score: X/5
    - Suggestion: Add more measurable metrics
    """
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": st.session_state.model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.3}  # More factual output
        }
    )
    
    if response.status_code == 200:
        return json.loads(response.text)["response"]
    return f"Error: {response.text}"

# File upload and text input
col1, col2 = st.columns(2)

with col1:
    st.subheader("Upload Your Resume")
    uploaded_file = st.file_uploader("PDF or TXT", type=["pdf", "txt"])
    
    resume_text = ""
    if uploaded_file:
        if uploaded_file.type == "application/pdf":
            with pdfplumber.open(uploaded_file) as pdf:
                resume_text = "\n".join([page.extract_text() for page in pdf.pages])
        else:
            resume_text = uploaded_file.read().decode()
        
        st.text_area("Resume Text", resume_text, height=300, key="resume_text")

with col2:
    st.subheader("Job Description")
    job_desc = st.text_area("Paste the job description", height=300, key="job_desc")
    
    if st.button("Analyze Resume", type="primary", disabled=not st.session_state.ollama_ready):
        if not resume_text or not job_desc:
            st.error("Please upload resume and enter job description")
        else:
            with st.spinner("Analyzing (may take 1-2 minutes)..."):
                start_time = time.time()
                analysis = analyze_resume(resume_text, job_desc)
                st.session_state.last_analysis = analysis
                st.success(f"Analysis completed in {time.time()-start_time:.1f} seconds")

# Display results
if "last_analysis" in st.session_state:
    st.divider()
    st.subheader("Analysis Results")
    
    # Parse the structured output
    if "### Resume Rating:" in st.session_state.last_analysis:
        parts = st.session_state.last_analysis.split("###")
        for part in parts[1:]:  # Skip empty first part
            header, *content = part.split("\n", 1)
            st.markdown(f"### {header.strip()}")
            st.markdown(content[0] if content else "")
    else:
        st.markdown(st.session_state.last_analysis)
    
    # Download analysis report
    st.download_button(
        label="Download Analysis Report",
        data=st.session_state.last_analysis,
        file_name="resume_analysis.md",
        mime="text/markdown"
    )

# Improvement tips section
st.divider()
st.subheader("General Resume Tips")
st.markdown("""
- **Quantify Achievements**: "Increased sales by 30%" instead of "Improved sales"
- **Action Verbs**: Use "led", "developed", "optimized" instead of "responsible for"
- **Tailor Keywords**: Mirror language from the job description
- **ATS-Friendly Format**: Avoid tables, graphics, and fancy fonts
- **1-2 Pages Max**: Concise is better for most industries
""")  