# 👁️ Eye Disease Diagnosis Expert System

## 📖 Project Overview
I developed an intelligent expert system that diagnoses **8 common eye diseases** based on patient symptoms using rule-based artificial intelligence. The system combines Python, Experta (an expert system shell), and Streamlit to create an interactive medical diagnosis tool with a modern web interface.

---

## 🎯 What I Built

### Knowledge Base & Diagnostic Engine
I created a comprehensive knowledge base containing diagnostic rules for 8 eye conditions including Conjunctivitis, Cataracts, Glaucoma, Dry Eye Syndrome, and Diabetic Retinopathy. Each disease has specific symptom patterns mapped out, allowing the system to identify multiple conditions simultaneously when symptoms overlap.

The expert system evaluates patient inputs against 25+ symptoms and integrates critical risk factors such as age, diabetes status, and family history. For each diagnosis, the system calculates confidence scores and provides severity assessments ranging from mild to severe/urgent cases.

### Interactive User Interface
I designed a modern, medical-themed web interface using Streamlit with a professional blue and black color scheme. The interface allows patients to:
- Select symptoms through an intuitive interactive checklist
- Enter personal health information and risk factors
- Receive real-time diagnostic results with visual severity indicators
- View treatment recommendations and urgency warnings

### Clinical Decision Support
Beyond simple diagnosis, I implemented a comprehensive decision support system that provides:
- **Urgency indicators** that flag severe conditions like glaucoma requiring immediate medical attention
- **Treatment recommendations** with general guidance appropriate for each diagnosed condition
- **Severity classification** to help patients understand the seriousness of their situation
- **Multi-condition diagnosis** capability when symptom patterns overlap

---

## 🏥 Diagnosed Eye Conditions

| Disease | Key Symptoms | Severity Level |
|---------|----------|----------|
| **Conjunctivitis** | Redness, discharge, itching | Moderate |
| **Cataracts** | Blurred vision, light sensitivity | Moderate-Severe |
| **Glaucoma** | Eye pain, vision loss, headache | SEVERE |
| **Dry Eye Syndrome** | Dryness, burning, gritty feeling | Mild-Moderate |
| **Diabetic Retinopathy** | Blurred vision, floaters (diabetics) | SEVERE |

---

## 🔧 Technical Implementation

I used **Experta** as the core inference engine, which applies forward-chaining logic to match symptom patterns against the disease knowledge base. The rule-based approach ensures transparent, explainable diagnoses that medical professionals can audit and validate.

The **Streamlit** framework allowed me to rapidly prototype and deploy an accessible web application without complex frontend development. Patients can access the system through any web browser, making it suitable for telemedicine or preliminary screening scenarios.

**Python** serves as the foundation, connecting the expert system logic with the user interface and managing the diagnostic workflow from symptom input to treatment recommendations.

---

## 💡 Clinical Impact

This expert system serves as a preliminary diagnostic tool that can help triage patients, identify urgent cases, and provide educational information about common eye conditions. While not a replacement for professional medical examination, it demonstrates how AI can augment healthcare delivery by providing quick initial assessments and appropriate urgency guidance.

The system's ability to flag severe conditions like glaucoma or diabetic retinopathy can help ensure patients seek timely professional care, potentially preventing vision loss or other serious complications.
