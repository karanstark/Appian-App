import streamlit as st
import time
from rag_engine import RAGEngine
from llm_engine import LLMEngine

# Page Config
st.set_page_config(page_title="JIT-AGENT // CYBER_GRID", layout="wide", page_icon="🤖")

# --- CYBERPUNK CSS INJECTION ---
st.markdown("""
<style>
    /* IMPORT FONTS */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Rajdhani:wght@300;500;700&display=swap');

    /* GLOBAL THEME OVERRIDES */
    /* Force background to dark regardless of theme */
    .stApp {
        background-color: #050505 !important;
        background-image: 
            linear-gradient(rgba(0, 255, 255, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 255, 0.05) 1px, transparent 1px) !important;
        background-size: 30px 30px !important;
    }

    /* TYPOGRAPHY - Force colors to override defaults */
    h1, h2, h3, h4, 
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4,
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, 
    div[data-testid="stMarkdownContainer"] p {
        font-family: 'Orbitron', sans-serif !important;
        color: #00f3ff !important;
        text-transform: uppercase !important;
        text-shadow: 0 0 5px rgba(0, 243, 255, 0.5);
    }
    
    /* General text readability */
    p, li, label, .stMarkdown, .stMarkdown p {
        color: #e0e0e0 !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-weight: 500;
    }

    /* NEO-CONTAINERS */
    .cyber-card {
        background: rgba(16, 20, 30, 0.9);
        border: 1px solid #00f3ff;
        border-radius: 5px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 0 15px rgba(0, 243, 255, 0.15);
        backdrop-filter: blur(8px);
    }
    
    /* Specifically target headers inside cards to ensure they pop */
    .cyber-card h3, .cyber-alert h3, .cyber-success h3 {
        color: #fff !important; 
        text-shadow: 0 0 8px rgba(0, 255, 255, 0.8) !important;
    }

    .cyber-alert {
        background: rgba(40, 0, 20, 0.9);
        border-left: 5px solid #ff0055;
        color: #ffcccc !important;
        padding: 15px;
        box-shadow: 0 0 15px rgba(255, 0, 85, 0.2);
    }

    .cyber-success {
        background: rgba(0, 40, 20, 0.9);
        border-left: 5px solid #00ff88;
        color: #ccffdd !important;
        padding: 15px;
        box-shadow: 0 0 15px rgba(0, 255, 136, 0.2);
    }

    /* SIDEBAR STYLING */
    [data-testid="stSidebar"] {
        background-color: #08080c !important;
        border-right: 1px solid #333;
    }
    
    /* WIDGET LABELS */
    .stSelectbox label, .stRadio label, .stMarkdown label {
        color: #00f3ff !important;
        font-size: 1rem !important;
    }
    
    /* BUTTONS */
    div.stButton > button {
        background: linear-gradient(45deg, #00c3ff, #0050ff) !important;
        color: #ffffff !important;
        border: 1px solid #00f3ff !important;
        text-shadow: 0 1px 2px black;
    }

</style>
""", unsafe_allow_html=True)

# --- BACKEND LOADERS ---
@st.cache_resource
def load_rag():
    rag = RAGEngine()
    rag.ingest_documents()
    return rag

@st.cache_resource
def load_llm():
    llm = LLMEngine()
    llm.load_model()
    return llm

def main():
    # --- HEADER ---
    st.markdown("""
        <div style='text-align: center; margin-bottom: 40px;'>
            <h1 style='font-size: 3rem; margin-bottom: 5px;'>AGENT // <span style='color:#ff0055'>NEXUS</span></h1>
            <p style='color: #888; letter-spacing: 3px; font-size: 0.9rem;'>JUST-IN-TIME KNOWLEDGE PROTOCOL v2.0</p>
        </div>
    """, unsafe_allow_html=True)

    # --- SIDEBAR CONTROL PANEL ---
    with st.sidebar:
        st.markdown("### ⚙️ CASE_PARAMETERS")
        st.markdown("---")
        claim_type = st.selectbox("ENTITY_TYPE [Claim]", ["Flood Insurance", "Fire Damage", "Auto Liability"])
        state = st.selectbox("GEO_LOC [State]", ["Florida", "California", "Texas", "New York"])
        priority = st.radio("THREAT_LEVEL [Priority]", ["Standard", "High", "Critical"])
        
        st.markdown("---")
        st.markdown("### 📡 SYSTEM_STATUS")
        st.markdown("`🟢 CORE: ONLINE`")
        st.markdown("`🟢 RAG: CONNECTED`")
        if st.button("INITIATE_SCAN", type="primary"):
            run_analysis = True
        else:
            run_analysis = False

    # --- MAIN DISPLAY AREA ---

    if run_analysis:
        # Progress Animation
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            status_text.text(f"SCANNING NEURAL NET... {i}%")
            progress_bar.progress(i + 1)
            time.sleep(0.01)
        
        status_text.text("DATA RETRIEVAL COMPLETE.")
        time.sleep(0.5)
        progress_bar.empty()
        status_text.empty()

        # LOGIC
        rag = load_rag()
        llm = load_llm()
            
        # 1. Analyze & Query
        query = f"{claim_type} regulations in {state} {priority} priority coverage limits waiting period"
            
        # 2. Retrieve
        retrieved_docs = rag.search(query, n_results=4)
        
        # 3. Generate Guidance (Using LLM)
        context_text = " ".join([d['content'] for d in retrieved_docs])
        
        if llm.pipeline:
            try:
                with st.spinner("GENERATING TACTICAL RESPONSE..."):
                    policy_summary = llm.generate(f"What are the mandatory requirements and coverage for {claim_type} in {state}?", context_text)
                    guidance_action = llm.generate(f"What is the action required for {priority} priority cases or regarding waiting periods?", context_text)
            except:
                    policy_summary = "NEURAL LINK FAILURE."
                    guidance_action = "MANUAL OVERRIDE REQUIRED."
        else:
            policy_summary = "MODEL OFFLINE. USING FALLBACK DATA."
            guidance_action = "MODEL OFFLINE. CHECK CONNECTION."

        # --- RESULTS GRID ---
        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown(f"""
            <div class='cyber-card'>
                <h3>🛡️ POLICY_SUMMARY</h3>
                <p style='font-size: 1.1rem; line-height: 1.6;'>{policy_summary}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Dynamic Class based on priority
            alert_class = "cyber-alert" if priority in ["High", "Critical"] else "cyber-success"
            st.markdown(f"""
            <div class='{alert_class}'>
                <h3>⚡ TACTICAL_GUIDANCE</h3>
                <p style='font-size: 1.1rem;'>{guidance_action}</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("<div class='cyber-card'><h3>📂 CITATION_LOG</h3>", unsafe_allow_html=True)
            for doc in retrieved_docs:
                source = doc['metadata']['source']
                page = doc['metadata']['page']
                with st.expander(f"RAW_DATA: {source}"):
                    st.markdown(f"**PAGE_REF:** {page}")
                    st.code(doc['content'], language="text")
            st.markdown("</div>", unsafe_allow_html=True)
            
            st.markdown("""
            <div class='cyber-card'>
                <h4 style='color: #888;'>DEBUG_STREAM</h4>
                <pre style='color: #0f0; font-size: 0.8rem;'>QUERY_HASH: {}</pre>
            </div>
            """.format(hash(query)), unsafe_allow_html=True)

    else:
        # IDLE STATE SCREEN
        st.markdown("""
        <div style='text-align: center; padding: 50px; opacity: 0.7;'>
            <h2 style='color: #333;'>AWAITING INPUT...</h2>
            <div style='background: #111; height: 2px; width: 200px; margin: 20px auto;'></div>
            <p>Select parameters from the control panel to begin analysis.</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
