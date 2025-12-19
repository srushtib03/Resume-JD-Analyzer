# Resume-JD-Analyzer: AI-Powered Career Suite

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://resume-jd-analyzer-srushtib.streamlit.app/)


**ResuMatch Pro** is a comprehensive resume optimizer. It uses **Google's Gemini 2.5 Flash** (Generative AI) and **Sentence-Transformers** (Semantic Search) to help job seekers align their resumes perfectly with job descriptions.

---

## 🔗 Live Demo
### [👉 Click Here to Try the App](https://resume-jd-analyzer-srushtib.streamlit.app/)

---

## 📹 Video Demonstration
*(Watch the video above to see the Resume Matcher, Cover Letter Generator, and ATS Optimizer in action!)*
Resume-JD-Analyzer.mp4
---

## ✨ Key Features

### 1. 📊 Smart Match Analysis
- **Semantic Scoring:** Uses **SBERT** (Vector Embeddings) to calculate a math-based compatibility score (0-100%) between the resume and JD.
- **AI Feedback:** Identifies specific strengths and missing keywords using Generative AI.

### 2. 📝 Automated Cover Letter Generator
- **Contextual Writing:** Writes a tailored cover letter connecting the candidate's *specific* projects to the job requirements.
- **PDF Export:** Includes a built-in engine (`FPDF`) to instantly download the cover letter as a professional PDF file.

### 3. 🛡️ ATS Rescue (Resume Optimizer)
- **Gap Detection:** Scans for high-priority keywords missing from the profile.
- **Auto-Rewrite:** Automatically rewrites the "Professional Summary" and "Skills" sections to include missing keywords naturally, helping candidates pass ATS filters.

---

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **AI Models:** Google Gemini 2.5 Flash, all-MiniLM-L6-v2 (SBERT)
- **Processing:** PyPDF2, Docx2txt
- **Visualization:** Matplotlib
- **Deployment:** Streamlit Community Cloud

---

## ⚙️ Installation & Setup (Run Locally)

If you want to run this project on your own machine:

1. **Clone the repository**
   ```bash
   git clone [https://github.com/srushtib03/Resume-JD-Analyzer.git](https://github.com/srushtib03/Resume-JD-Analyzer.git)
   cd Resume-JD-Analyzer
