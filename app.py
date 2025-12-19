import streamlit as st
import google.generativeai as genai
import pdfplumber
import docx2txt
from sentence_transformers import SentenceTransformer, util
from fpdf import FPDF  # <--- Library for PDF Generation

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="ResuMatch Pro", layout="wide")

# --- 2. SETUP & SECRETS ---
if "GOOGLE_API_KEY" in st.secrets:
    api_key = st.secrets["GOOGLE_API_KEY"]
else:
    st.error("⚠️ API Key missing! Please create a .streamlit/secrets.toml file.")
    st.stop()

genai.configure(api_key=api_key)

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

embed_model = load_embedding_model()

# --- 3. HELPER FUNCTIONS ---
def extract_text_from_file(uploaded_file):
    text = ""
    try:
        if uploaded_file.type == "application/pdf":
            with pdfplumber.open(uploaded_file) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            text = docx2txt.process(uploaded_file)
    except Exception as e:
        st.error(f"Error reading file: {e}")
    return text

def get_gemini_response(prompt):
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error connecting to AI: {str(e)}"

# [NEW FEATURE] Function to create downloadable PDF
def create_pdf(text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    # Fix for special characters (like bullets) breaking the PDF
    text = text.encode('latin-1', 'replace').decode('latin-1')
    pdf.multi_cell(0, 10, txt=text)
    return pdf.output(dest='S').encode('latin-1')

# --- 4. THE UI ---
st.title("🚀 ResuMatch Pro: Career Suite")
st.markdown("### Matcher | Cover Letter (PDF) | ATS Rescue")

# Sidebar
with st.sidebar:
    st.header("📂 1. Input Data")
    uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])
    jd_text = st.text_area("Paste Job Description", height=300)
    process_btn = st.button("🧠 Analyze Data")
    st.markdown("---")
    st.markdown("### 👨‍💻 Built By Srushti Banugade")
    st.caption("Tech Stack: Streamlit, Python, Gemini Pro, SBERT")

# --- 5. MAIN LOGIC ---
if 'resume_text' not in st.session_state and uploaded_file:
    st.session_state.resume_text = extract_text_from_file(uploaded_file)

if process_btn and uploaded_file and jd_text:
    st.session_state.resume_text = extract_text_from_file(uploaded_file)
    st.session_state.run_analysis = True

if st.session_state.get('run_analysis') and uploaded_file and jd_text:
    
    resume_text = st.session_state.resume_text
    
    # TABS FOR FEATURES
    tab1, tab2, tab3 = st.tabs(["📊 Match Report", "📝 Cover Letter (PDF)", "🛡️ ATS Rescue"])

    # === TAB 1: MATCH REPORT ===
    with tab1:
        st.header("Match Analysis")
        with st.spinner('Calculating...'):
            embeddings1 = embed_model.encode(resume_text, convert_to_tensor=True)
            embeddings2 = embed_model.encode(jd_text, convert_to_tensor=True)
            cosine_score = util.pytorch_cos_sim(embeddings1, embeddings2).item()
            match_percentage = round(cosine_score * 100, 2)
            
            col1, col2 = st.columns([1,3])
            with col1:
                st.metric("Score", f"{match_percentage}%")
            with col2:
                st.progress(match_percentage / 100)
            
            prompt_match = f"""
            Act as a recruiter. Analyze this RESUME vs JD.
            RESUME: {resume_text[:2000]}
            JD: {jd_text[:2000]}
            
            Output in Markdown:
            1. **Strengths:** (3 bullet points)
            2. **Missing Skills:** (3 bullet points)
            3. **Quick Fixes:** (2 sentences)
            """
            st.markdown(get_gemini_response(prompt_match))

    # === TAB 2: COVER LETTER & PDF [FEATURE 1 REQUESTED] ===
    with tab2:
        st.header("✍️ Cover Letter Generator")
        
        c1, c2 = st.columns(2)
        with c1: manager = st.text_input("Manager Name", "Hiring Manager")
        with c2: company = st.text_input("Company", "the company")
        
        if st.button("Generate Draft"):
            with st.spinner('Writing...'):
                cl_prompt = f"""
                Write a professional cover letter connecting the candidate's specific projects to the JD.
                Resume: {resume_text[:2500]}
                JD: {jd_text[:2000]}
                Manager: {manager}
                Company: {company}
                Keep it concise and punchy.
                """
                cl_text = get_gemini_response(cl_prompt)
                st.session_state.cl_text = cl_text
        
        # Show Download Button only if text exists
        if 'cl_text' in st.session_state:
            st.text_area("Preview:", st.session_state.cl_text, height=400)
            
            # Create PDF
            pdf_bytes = create_pdf(st.session_state.cl_text)
            
            st.download_button(
                label="📄 Download as PDF", 
                data=pdf_bytes, 
                file_name="Cover_Letter.pdf", 
                mime="application/pdf"
            )

    # === TAB 3: ATS RESUME OPTIMIZER [FEATURE 2 REQUESTED] ===
    with tab3:
        st.header("🛡️ ATS Resume Rescue")
        st.info("The AI identifies the gap between your resume and the JD, then rewrites your 'Summary' and 'Skills' to close that gap.")
        
        if st.button("Optimize My Resume For ATS"):
            with st.spinner('Optimizing for ATS...'):
                ats_prompt = f"""
                You are an expert ATS (Applicant Tracking System) optimizer.
                
                TASK:
                1. Identify the top 5 high-priority keywords/skills in the JD that are MISSING or WEAK in the Resume.
                2. Rewrite the candidate's "Professional Summary" to include these keywords naturally.
                3. Create a new "Technical Skills" section that aligns perfectly with the JD.
                
                RESUME: {resume_text[:2500]}
                JD: {jd_text[:2000]}
                
                OUTPUT FORMAT (Markdown):
                ### ⚠️ Detected Gaps
                (List the missing keywords)
                
                ### ✅ Optimized Profile Summary (Copy-Paste this)
                (The rewritten summary)
                
                ### ✅ Optimized Skills Section (Copy-Paste this)
                (The rewritten skills list)
                """
                
                ats_suggestion = get_gemini_response(ats_prompt)
                st.markdown(ats_suggestion)

elif process_btn:
    st.warning("Please upload files first.")
else:
    st.info("👈 Start by uploading your resume in the sidebar.")