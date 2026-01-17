"""
Eye Disease Expert System - Streamlit UI with Complete Reset
Modern medical-themed interface with blue and black color scheme
"""

import streamlit as st
from eye_disease_kb import EyeDiseaseExpertSystem, EyeDisease, SYMPTOMS, SYMPTOM_LABELS
from experta import Fact

# Page configuration
st.set_page_config(
    page_title="Eye Disease Diagnosis System",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for medical blue and black theme
st.markdown("""
    <style>
    /* Main theme colors */
    :root {
        --primary-blue: #1e3a8a;
        --secondary-blue: #3b82f6;
        --light-blue: #dbeafe;
        --dark-bg: #0f172a;
        --card-bg: #1e293b;
    }
    
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    }
    
    /* Headers */
    h1 {
        color: #3b82f6 !important;
        text-align: center;
        padding: 20px;
        background: linear-gradient(90deg, #1e3a8a, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    
    h2, h3 {
        color: #60a5fa !important;
    }
    
    /* Cards/Containers */
    .css-1r6slb0, .css-12oz5g7 {
        background-color: #1e293b;
        border-radius: 10px;
        padding: 20px;
        border: 1px solid #3b82f6;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background-color: #1e293b;
    }

    /* Stronger sidebar contrast & text visibility (works across Streamlit versions)
       Use data-testid selector to target sidebar and force readable colors for
       headings, labels and widget text. */
    [data-testid="stSidebar"] {
        background-color: #0b1220 !important; /* slightly darker for contrast */
        color: #e2e8f0 !important;
    }

    /* Make all text inside the sidebar visible (labels, placeholders, markdown) */
    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }

    /* Sidebar headings should use the accent blue */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4 {
        color: #60a5fa !important;
    }

    /* Text inputs and placeholders in the sidebar */
    [data-testid="stSidebar"] input::placeholder {
        color: #9ca3af !important;
        opacity: 1 !important;
    }

    /* Improve contrast for checkbox/label text and info boxes inside the sidebar */
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stCheckbox,
    [data-testid="stSidebar"] .stTextInput {
        color: #e2e8f0 !important;
    }

    /* User requested: inputs in left (sidebar) and selected symptoms and patient age should be BLACK */
    /* Make sidebar form inputs and number inputs use black text */
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] textarea,
    [data-testid="stSidebar"] .stTextInput,
    [data-testid="stSidebar"] .stNumberInput,
    [data-testid="stSidebar"] .stNumberInput input {
        color: #000000 !important;
    }

    /* Make checkbox labels (symptoms) in main content black for visibility */
    .stCheckbox, .stCheckbox label, .stCheckbox > div {
        color: #000000 !important;
    }

    /* Make the Patient Age metric and value black in the main stats area */
    .stMetric, .stMetric label, .stMetricValue, .stMetric * {
        color: #000000 !important;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #1e3a8a, #3b82f6);
        color: white;
        border: none;
        padding: 10px 30px;
        font-size: 16px;
        font-weight: bold;
        border-radius: 8px;
        width: 100%;
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        background: linear-gradient(90deg, #3b82f6, #60a5fa);
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(59, 130, 246, 0.4);
    }
    
    /* Info boxes */
    .stAlert {
        background-color: #1e293b;
        border-left: 4px solid #3b82f6;
        color: #e2e8f0;
    }
    
    /* Text */
    p, li, label {
        color: #e2e8f0 !important;
    }
    
    /* Checkboxes */
    .stCheckbox {
        color: #e2e8f0 !important;
    }
    
    /* Medical card styling */
    .medical-card {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        border-radius: 15px;
        padding: 25px;
        margin: 15px 0;
        border: 2px solid #3b82f6;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.2);
    }
    
    .diagnosis-header {
        background: linear-gradient(90deg, #1e3a8a, #3b82f6);
        color: white;
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 15px;
        font-size: 1.3em;
        font-weight: bold;
    }
    
    .severity-urgent {
        background-color: #7f1d1d;
        color: #fecaca;
        padding: 10px;
        border-radius: 8px;
        font-weight: bold;
        border: 2px solid #ef4444;
    }
    
    .severity-moderate {
        background-color: #78350f;
        color: #fed7aa;
        padding: 10px;
        border-radius: 8px;
        font-weight: bold;
        border: 2px solid #f97316;
    }
    
    .severity-mild {
        background-color: #14532d;
        color: #bbf7d0;
        padding: 10px;
        border-radius: 8px;
        font-weight: bold;
        border: 2px solid #22c55e;
    }
    
    /* Progress indicator */
    .stProgress > div > div {
        background-color: #3b82f6;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'diagnosed' not in st.session_state:
    st.session_state.diagnosed = False
if 'diagnosis_results' not in st.session_state:
    st.session_state.diagnosis_results = []
if 'reset_trigger' not in st.session_state:
    st.session_state.reset_trigger = 0

# Function to reset all symptoms
def reset_all():
    st.session_state.diagnosed = False
    st.session_state.diagnosis_results = []
    st.session_state.reset_trigger += 1
    # Clear all symptom checkboxes
    for category, symptom_list in SYMPTOMS.items():
        for symptom in symptom_list:
            if symptom in st.session_state:
                st.session_state[symptom] = False

# Header
st.markdown("# 👁️ Eye Disease Diagnosis Expert System")
st.markdown("### AI-Powered Medical Diagnosis Assistant")
st.markdown("---")

# Sidebar - Patient Information
with st.sidebar:
    st.markdown("## 📋 Patient Information")
    
    patient_name = st.text_input("Patient Name (Optional)", placeholder="John Doe", key=f"patient_name_{st.session_state.reset_trigger}")
    age = st.number_input("Age", min_value=1, max_value=120, value=30, step=1, key=f"age_{st.session_state.reset_trigger}")
    
    st.markdown("### 🏥 Medical History")
    has_diabetes = st.checkbox("Do you have Diabetes?", key=f"diabetes_{st.session_state.reset_trigger}")
    family_history = st.checkbox("Family history of eye diseases?", key=f"family_{st.session_state.reset_trigger}")
    
    st.markdown("---")
    st.markdown("### ℹ️ About This System")
    st.info("""
    This expert system can diagnose 8 common eye conditions:
    
    • Conjunctivitis (Pink Eye)
    • Cataracts
    • Glaucoma
    • Dry Eye Syndrome
    • Diabetic Retinopathy
    • Macular Degeneration
    • Stye
    • Uveitis
    
    ⚠️ **Important:** This is a diagnostic aid tool. Always consult with a qualified healthcare professional.
    """)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("## 🔍 Select Your Symptoms")
    st.markdown("Check all symptoms you are experiencing:")
    
    selected_symptoms = {}
    
    # Display symptoms by category
    for category, symptom_list in SYMPTOMS.items():
        st.markdown(f"### {category}")
        cols = st.columns(2)
        for idx, symptom in enumerate(symptom_list):
            with cols[idx % 2]:
                selected_symptoms[symptom] = st.checkbox(
                    SYMPTOM_LABELS[symptom],
                    key=f"{symptom}_{st.session_state.reset_trigger}"
                )
        st.markdown("---")

with col2:
    st.markdown("## 🎯 Quick Stats")
    
    # Count selected symptoms
    symptom_count = sum(selected_symptoms.values())
    
    st.metric("Symptoms Selected", symptom_count)
    st.metric("Patient Age", age)
    
    if has_diabetes:
        st.warning("⚠️ Diabetes Risk Factor Noted")
    
    st.markdown("---")
    
    # Progress indicator
    if symptom_count > 0:
        progress = min(symptom_count / 5, 1.0)  # Max at 5 symptoms
        st.progress(progress)
        st.caption(f"{int(progress*100)}% diagnosis confidence")

# Diagnosis button
st.markdown("---")
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])

with col_btn2:
    if st.button("🔬 DIAGNOSE", key="diagnose_btn"):
        if symptom_count == 0:
            st.error("❌ Please select at least one symptom to proceed with diagnosis.")
        else:
            with st.spinner("🔄 Analyzing symptoms and running expert system..."):
                # Create expert system instance
                engine = EyeDiseaseExpertSystem()
                engine.reset()
                
                # Declare facts based on user input
                engine.declare(EyeDisease(age=age))
                engine.declare(EyeDisease(has_diabetes=has_diabetes))
                
                # Add selected symptoms
                for symptom, is_selected in selected_symptoms.items():
                    if is_selected:
                        engine.declare(EyeDisease(**{symptom: True}))
                
                # Run the inference engine
                engine.run()
                
                # Get diagnosis results
                st.session_state.diagnosis_results = engine.get_diagnosis()
                st.session_state.diagnosed = True

# Display diagnosis results
if st.session_state.diagnosed and st.session_state.diagnosis_results:
    st.markdown("---")
    st.markdown("# 📊 Diagnosis Results")
    
    for idx, diagnosis in enumerate(st.session_state.diagnosis_results):
        st.markdown(f"""
        <div class="medical-card">
            <div class="diagnosis-header">
                🏥 Diagnosis #{idx + 1}: {diagnosis['disease']}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Severity indicator
        severity = diagnosis['severity'].upper()
        if 'URGENT' in severity or 'SEVERE' in severity:
            st.markdown(f"""
            <div class="severity-urgent">
                🚨 SEVERITY: {diagnosis['severity']}
            </div>
            """, unsafe_allow_html=True)
        elif 'MODERATE' in severity:
            st.markdown(f"""
            <div class="severity-moderate">
                ⚠️ SEVERITY: {diagnosis['severity']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="severity-mild">
                ✅ SEVERITY: {diagnosis['severity']}
            </div>
            """, unsafe_allow_html=True)
        
        # Details
        col_a, col_b = st.columns(2)
        
        with col_a:
            st.markdown(f"**🎯 Confidence Level:** {diagnosis['confidence']}")
            st.markdown("**📝 Description:**")
            st.info(diagnosis['description'])
            
            st.markdown("**🔬 Possible Causes:**")
            st.info(diagnosis['causes'])
        
        with col_b:
            st.markdown("**💊 Recommended Treatment:**")
            treatment_html = "<ul>"
            for treatment in diagnosis['treatment']:
                treatment_html += f"<li>{treatment}</li>"
            treatment_html += "</ul>"
            st.markdown(treatment_html, unsafe_allow_html=True)
            
            st.markdown("**⏰ Urgency:**")
            st.warning(diagnosis['urgency'])
        
        st.markdown("---")
    
    # Reset button
    col_r1, col_r2, col_r3 = st.columns([1, 2, 1])
    with col_r2:
        if st.button("🔄 New Diagnosis", key="reset_btn"):
            reset_all()
            st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #94a3b8; padding: 20px;'>
    <p>👁️ Eye Disease Diagnosis Expert System v1.0</p>
    <p>⚕️ For Educational Purposes Only | Always Consult a Healthcare Professional</p>
    <p>Developed using Experta Expert System Shell & Streamlit</p>
</div>
""", unsafe_allow_html=True)