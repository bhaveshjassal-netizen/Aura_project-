import os
import pickle
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as gr
import streamlit as st

# Import career details and helpers
from src.utils import CAREER_DETAILS, split_tokenizer

# Setup page config
st.set_page_config(
    page_title="Aura - Indian Career Recommendation System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Slate/Indigo theme & Glassmorphism
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Main container and body styling - Remove hardcoded backgrounds so native theme handles it */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        color: var(--text-color);
        font-weight: 700;
    }
    
    /* Glowing Headers */
    .logo-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 16px;
        margin-bottom: 0.5rem;
        flex-wrap: wrap;
    }
    
    .logo-svg {
        width: 48px;
        height: 48px;
        filter: drop-shadow(0 4px 6px rgba(99, 102, 241, 0.35));
        flex-shrink: 0;
    }
    
    .hero-title-text {
        background: linear-gradient(135deg, #a78bfa 0%, #6366f1 50%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        letter-spacing: -1px;
        text-align: center;
    }
    
    .hero-subtitle {
        color: var(--text-color);
        opacity: 0.75;
        font-size: 1.15rem;
        text-align: center;
        margin-bottom: 2.5rem;
        font-weight: 400;
    }
    
    /* Custom Sidebar styling - Remove background color to let native theme apply */
    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.15);
    }
    
    /* Dynamic Glassmorphic cards */
    .card {
        background: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    }
    
    .card:hover {
        transform: translateY(-4px);
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 12px 20px -8px rgba(99, 102, 241, 0.3);
    }
    
    /* Recommendation Card Styling with dynamic secondary background */
    .rec-card-1 {
        border-left: 5px solid #a78bfa;
        background: linear-gradient(145deg, rgba(167, 139, 250, 0.1) 0%, var(--secondary-background-color) 100%);
    }
    .rec-card-2 {
        border-left: 5px solid #6366f1;
        background: linear-gradient(145deg, rgba(99, 102, 241, 0.1) 0%, var(--secondary-background-color) 100%);
    }
    .rec-card-3 {
        border-left: 5px solid #3b82f6;
        background: linear-gradient(145deg, rgba(59, 130, 246, 0.1) 0%, var(--secondary-background-color) 100%);
    }
    
    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.75rem;
    }
    
    /* Default Match Pills for high readability in both modes */
    .match-pill {
        background: rgba(99, 102, 241, 0.12);
        color: #4f46e5;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid rgba(99, 102, 241, 0.35);
    }
    
    .match-pill-high {
        background: rgba(167, 139, 250, 0.12);
        color: #7c3aed;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid rgba(167, 139, 250, 0.35);
    }
    
    .stat-label {
        font-size: 0.8rem;
        color: var(--text-color);
        opacity: 0.7;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stat-value {
        font-size: 1.1rem;
        font-weight: 600;
        color: var(--text-color);
    }
    
    .badge {
        display: inline-block;
        background: var(--secondary-background-color);
        color: var(--text-color);
        padding: 0.2rem 0.5rem;
        margin-right: 0.4rem;
        margin-bottom: 0.4rem;
        border-radius: 4px;
        font-size: 0.78rem;
        border: 1px solid rgba(128, 128, 128, 0.2);
    }
    
    .roadmap-step {
        display: flex;
        margin-bottom: 0.8rem;
        align-items: flex-start;
    }
    
    .roadmap-number {
        background: #6366f1;
        color: #ffffff;
        width: 24px;
        height: 24px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.8rem;
        font-weight: bold;
        margin-right: 0.75rem;
        margin-top: 2px;
        flex-shrink: 0;
    }
    
    .roadmap-text {
        font-size: 0.92rem;
        color: var(--text-color);
    }
    
    /* Styled Submit Button */
    div.stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%);
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        font-weight: 600;
        border-radius: 8px;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #818cf8 0%, #6366f1 100%);
        box-shadow: 0 6px 18px rgba(99, 102, 241, 0.45);
        transform: translateY(-2px);
    }
    
    /* Success Alert custom css */
    div[data-testid="stNotification"] {
        background-color: rgba(6, 78, 59, 0.1);
        border: 1px solid #064e3b;
        color: #10b981;
    }
    
    /* Media query specific overrides for system light mode preferences */
    @media (prefers-color-scheme: light) {
        .match-pill {
            color: #312e81;
            background: rgba(99, 102, 241, 0.15);
        }
        .match-pill-high {
            color: #4c1d95;
            background: rgba(167, 139, 250, 0.15);
        }
    }
</style>
""", unsafe_allow_html=True)

# Helper function to load model and preprocessors
@st.cache_resource
def load_ml_assets():
    model_path = "data/model.pkl"
    maps_path = "data/preprocess_maps.pkl"
    data_path = "data/student_data.csv"
    
    # Self-healing: auto-generate data and train model if assets are missing
    if not os.path.exists(model_path) or not os.path.exists(maps_path):
        try:
            # Inline imports to avoid load-time circular dependencies
            from src.data_generator import generate_student_data
            from src.model import train_and_save_model
            
            os.makedirs("data", exist_ok=True)
            if not os.path.exists(data_path):
                df = generate_student_data(500)
                df.to_csv(data_path, index=False)
                
            train_and_save_model(data_path=data_path, model_dir="data")
        except Exception as e:
            st.error(f"Failed to auto-train model assets: {e}")
            return None, None
            
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    with open(maps_path, 'rb') as f:
        maps = pickle.load(f)
        
    return model, maps

model, preprocess_maps = load_ml_assets()

# Sidebar: Input Form
st.sidebar.markdown("<h2 style='text-align: center; color: var(--text-color); font-size: 1.6rem;'>🎓 Profile Inputs</h2>", unsafe_allow_html=True)
st.sidebar.write("Specify your academic scores, stream, and skill preferences below to calculate recommendations.")

if preprocess_maps is None:
    st.warning("⚠️ ML Model and Preprocessor assets were not found! Please run the training pipeline first.")
    st.info("💡 You can generate data and train the model using standard script invocations.")
    # Show dummy values if files not trained yet, but prevent error
    skills_list = ["Python", "Excel", "Tally", "Communication", "Leadership"]
    interests_list = ["Coding", "Finance", "Healthcare", "Design", "Writing"]
    streams_list = ["PCM", "PCB", "Commerce", "Arts"]
else:
    skills_list = preprocess_maps['skills']
    interests_list = preprocess_maps['interests']
    streams_list = preprocess_maps['streams']

# 1. Academic Performance
st.sidebar.markdown("### 📝 Academic Scores")
tenth_pct = st.sidebar.slider("10th Standard Percentage (%)", 35.0, 100.0, 75.0, step=0.5)
stream = st.sidebar.selectbox("12th Standard Stream", streams_list)

# Conditional input fields based on 12th Stream
math_marks = 0
bio_marks = 0
acc_marks = 0

if stream == "PCM":
    math_marks = st.sidebar.slider("12th Mathematics Marks (out of 100)", 0, 100, 75)
elif stream == "PCB":
    bio_marks = st.sidebar.slider("12th Biology Marks (out of 100)", 0, 100, 75)
elif stream == "Commerce":
    acc_marks = st.sidebar.slider("12th Accountancy Marks (out of 100)", 0, 100, 75)
    has_math = st.sidebar.checkbox("Took Mathematics in Commerce?")
    if has_math:
        math_marks = st.sidebar.slider("12th Mathematics Marks (out of 100)", 0, 100, 60)
elif stream == "Arts":
    st.sidebar.info("💡 Arts student scores are mapped generalistically. Math, Biology, & Accountancy marks are not required.")

# 2. Skills and Interests
st.sidebar.markdown("### 🛠️ Skills & Interests")
selected_skills = st.sidebar.multiselect(
    "Select Technical Skills (Choose 2-5)", 
    options=skills_list,
    default=skills_list[:2] if len(skills_list) > 2 else skills_list
)
selected_interests = st.sidebar.multiselect(
    "Select Core Interests (Choose 2-5)", 
    options=interests_list,
    default=interests_list[:2] if len(interests_list) > 2 else interests_list
)

submit_clicked = st.sidebar.button("Generate Career Pathway")

# Title / Hero Section
st.markdown('''
<div class="hero-title logo-container">
    <svg class="logo-svg" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M12 3L1 9L12 15L21 10.09V17H23V9L12 3Z" fill="url(#logo-grad)" />
        <path d="M5 12.5V17C5 19.21 8.13 21 12 21C15.87 21 19 19.21 19 17V12.5L12 16.33L5 12.5Z" fill="url(#logo-grad)" />
        <defs>
            <linearGradient id="logo-grad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#a78bfa" />
                <stop offset="50%" stop-color="#6366f1" />
                <stop offset="100%" stop-color="#3b82f6" />
            </linearGradient>
        </defs>
    </svg>
    <div class="hero-title-text">AURA CAREER GUIDANCE</div>
</div>
''', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Predictive Career Alignment System for Indian Secondary & Higher Secondary Students</div>', unsafe_allow_html=True)

# Main Page Layout (Tabs)
tab_recommend, tab_explorer, tab_analytics = st.tabs([
    "🚀 Career Recommendations", 
    "📚 Indian Careers Catalog", 
    "📊 Dataset & Model Analytics"
])

# ----------------- TAB 1: RECOMMENDATIONS -----------------
with tab_recommend:
    if not submit_clicked and 'predicted' not in st.session_state:
        # Initial Welcome Screen
        st.markdown("""
        <div class="card" style="text-align: center; padding: 3rem 1.5rem;">
            <div style="display: flex; justify-content: center; margin-bottom: 1.5rem;">
                <svg style="width: 64px; height: 64px; filter: drop-shadow(0 4px 8px rgba(99, 102, 241, 0.45));" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M12 3L1 9L12 15L21 10.09V17H23V9L12 3Z" fill="url(#logo-grad-welcome)" />
                    <path d="M5 12.5V17C5 19.21 8.13 21 12 21C15.87 21 19 19.21 19 17V12.5L12 16.33L5 12.5Z" fill="url(#logo-grad-welcome)" />
                    <defs>
                        <linearGradient id="logo-grad-welcome" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#a78bfa" />
                            <stop offset="50%" stop-color="#6366f1" />
                            <stop offset="100%" stop-color="#3b82f6" />
                        </linearGradient>
                    </defs>
                </svg>
            </div>
            <h3 style="color: #6366f1; margin-bottom: 1rem;">Welcome to Aura Career Guidance!</h3>
            <p style="opacity: 0.85; max-width: 650px; margin: 0 auto 2rem; line-height: 1.6;">
                Aura combines Indian secondary education metrics (10th/12th percentages, specific stream choices, subject marks) with your personal skills and core interests to recommend the most suitable professional paths using a machine learning model.
            </p>
            <div style="font-size: 0.9rem; opacity: 0.7;">
                ⬅️ Fill out your profile details in the left sidebar and click <b>Generate Career Pathway</b> to begin.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Set session state to preserve prediction results across tab clicks
        st.session_state['predicted'] = True
        
        if model is None:
            st.error("Error: Could not load the machine learning model. Verify training in the Analytics tab.")
        else:
            # Prepare inputs for prediction
            input_row = pd.DataFrame([{
                "10th_Percentage": tenth_pct,
                "12th_Stream": stream,
                "12th_Math_Marks": math_marks,
                "12th_Biology_Marks": bio_marks,
                "12th_Accountancy_Marks": acc_marks,
                "Technical_Skills": ", ".join(selected_skills),
                "Core_Interests": ", ".join(selected_interests)
            }])
            
            # Predict probabilities
            try:
                probabilities = model.predict_proba(input_row)[0]
                classes = model.classes_
                
                # Pair classes and probabilities and sort
                recommendations = sorted(
                    zip(classes, probabilities), 
                    key=lambda x: x[1], 
                    reverse=True
                )
                
                st.markdown("### 🌟 Your Career Compatibility Report")
                st.write("Based on our Machine Learning analysis, here are the top 3 career pathways aligned with your profile:")
                
                col1, col2, col3 = st.columns(3)
                cols = [col1, col2, col3]
                
                # Display Top 3 Recommendations
                for rank, (career_name, prob) in enumerate(recommendations[:3], 1):
                    with cols[rank - 1]:
                        prob_pct = int(prob * 100)
                        pill_class = "match-pill-high" if rank == 1 else "match-pill"
                        card_class = f"card rec-card-{rank}"
                        
                        career_info = CAREER_DETAILS.get(career_name, {
                            "title": career_name,
                            "description": "Information not available.",
                            "stream_requirement": "N/A",
                            "exams": [],
                            "colleges": [],
                            "salary": "N/A",
                            "roadmap": []
                        })
                        
                        # Generate HTML for card
                        card_html = f"""
                        <div class="{card_class}">
                            <div class="card-header">
                                <span class="stat-label" style="font-weight: 700; color: #6366f1;">RANK #{rank}</span>
                                <span class="{pill_class}">{prob_pct}% Match</span>
                            </div>
                            <h3 style="margin-bottom: 0.5rem; font-size: 1.4rem;">{career_info['title']}</h3>
                            <p style="opacity: 0.8; font-size: 0.88rem; line-height: 1.5; min-height: 80px; margin-bottom: 1rem;">
                                {career_info['description']}
                            </p>
                            <hr style="border-color: rgba(128,128,128,0.15); margin: 0.75rem 0;">
                            <div style="margin-bottom: 0.5rem;">
                                <div class="stat-label">Recommended Stream</div>
                                <div class="stat-value" style="font-size: 0.95rem;">{career_info['stream_requirement']}</div>
                            </div>
                            <div>
                                <div class="stat-label">Avg. Entry Package</div>
                                <div class="stat-value" style="font-size: 0.95rem; color: #059669;">{career_info['salary']}</div>
                            </div>
                        </div>
                        """
                        st.markdown(card_html, unsafe_allow_html=True)
                        
                        # Expandable roadmap details
                        with st.expander(f"🗺️ View Step-by-Step Roadmap"):
                            st.markdown("#### 🎒 National Entrance Exams")
                            if career_info['exams']:
                                for ex in career_info['exams']:
                                    st.markdown(f'<span class="badge">{ex}</span>', unsafe_allow_html=True)
                            else:
                                st.write("Direct admission / Merit-based")
                                
                            st.markdown("#### 🏫 Top Institutes in India")
                            st.write(", ".join(career_info['colleges']))
                            
                            st.markdown("#### 📍 Career Pathway")
                            for idx, step in enumerate(career_info['roadmap'], 1):
                                st.markdown(f"""
                                <div class="roadmap-step">
                                    <div class="roadmap-number">{idx}</div>
                                    <div class="roadmap-text">{step}</div>
                                </div>
                                """, unsafe_allow_html=True)
                                
                # Match scores chart
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("### 📊 Complete Compatibility Spectrum")
                
                all_rec_df = pd.DataFrame({
                    'Career': [CAREER_DETAILS.get(c, {'title': c})['title'] for c, _ in recommendations],
                    'Match Probability (%)': [round(p * 100, 1) for _, p in recommendations]
                }).sort_values(by='Match Probability (%)', ascending=True)
                
                fig = px.bar(
                    all_rec_df,
                    x='Match Probability (%)',
                    y='Career',
                    orientation='h',
                    color='Match Probability (%)',
                    color_continuous_scale=['#4f46e5', '#818cf8', '#a78bfa']
                )
                fig.update_layout(
                    font=dict(color='#888888'),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=0, r=0, t=10, b=10),
                    height=350,
                    xaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)', range=[0, 100]),
                    yaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)')
                )
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"Prediction Error: {str(e)}")

# ----------------- TAB 2: EXPLORER -----------------
with tab_explorer:
    st.markdown("### 📚 Guidebook for Higher Education & Career Streams in India")
    st.write("Browse details about different professional pathways, entrance examinations, average salary scales, and colleges across India.")
    
    selected_explore_career = st.selectbox(
        "Select a Career to Explore:", 
        options=list(CAREER_DETAILS.keys())
    )
    
    details = CAREER_DETAILS[selected_explore_career]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div class="card" style="border-top: 4px solid #6366f1;">
            <h3 style="margin-bottom:0.5rem;">{details['title']}</h3>
            <p style="opacity:0.8; font-size:0.95rem; line-height:1.6; margin-bottom:1.5rem;">{details['description']}</p>
            <div style="margin-bottom:1rem;">
                <span class="stat-label">12th Stream Requirement</span>
                <div class="stat-value" style="color:#6366f1;">{details['stream_requirement']}</div>
            </div>
            <div>
                <span class="stat-label">Average Starting Package</span>
                <div class="stat-value" style="color:#059669;">{details['salary']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="card">
            <h3>🎓 Education Roadmap & Admission Procedure</h3>
            <hr style="border-color: rgba(128,128,128,0.15); margin-top: 0.5rem; margin-bottom: 1.5rem;">
        """, unsafe_allow_html=True)
        
        st.write("#### 🎯 Important Entrance Exams")
        if details['exams']:
            for ex in details['exams']:
                st.markdown(f'<span class="badge" style="font-size:0.85rem; padding: 0.3rem 0.75rem;">{ex}</span>', unsafe_allow_html=True)
        else:
            st.write("Admissions are generally based on board examination cutoffs or direct university assessments.")
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.write("#### 🏫 Reputed Institutions & Colleges")
        st.write(f"_{', '.join(details['colleges'])}_")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.write("#### 🪜 Path Progression")
        for idx, step in enumerate(details['roadmap'], 1):
            st.markdown(f"""
            <div class="roadmap-step">
                <div class="roadmap-number" style="background:#818cf8;">{idx}</div>
                <div class="roadmap-text" style="font-size:0.98rem; color:var(--text-color);">{step}</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- TAB 3: DATASET & MODEL ANALYTICS -----------------
with tab_analytics:
    st.markdown("### 📊 Dataset and Machine Learning Dashboard")
    st.write("Below are insights generated from the mock dataset `student_data.csv` and details of the trained classification model pipeline.")
    
    # Load dataset
    csv_path = "data/student_data.csv"
    if not os.path.exists(csv_path):
        st.warning("⚠️ Dataset file student_data.csv is not generated yet. Please generate the data first.")
        
        # Add manual data generation option if files are missing
        if st.button("Generate student_data.csv (500 rows)"):
            try:
                from src.data_generator import generate_student_data
                df = generate_student_data(500)
                os.makedirs("data", exist_ok=True)
                df.to_csv(csv_path, index=False)
                st.success("Successfully generated dataset! Re-loading page...")
                st.rerun()
            except Exception as ex:
                st.error(f"Failed to generate dataset: {str(ex)}")
    else:
        df = pd.read_csv(csv_path)
        
        st.markdown("#### 📂 Dataset Preview (First 5 Rows)")
        st.dataframe(df.head(), use_container_width=True)
        
        # Row layout for datasets insights
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🏷️ Careers Distribution in Dataset")
            career_counts = df['Recommended_Career'].value_counts().reset_index()
            career_counts.columns = ['Career', 'Count']
            
            fig = px.bar(
                    career_counts,
                    x='Count',
                    y='Career',
                    orientation='h',
                    color='Count',
                    color_continuous_scale='teal'
            )
            fig.update_layout(
                font=dict(color='#888888'),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=10, b=10),
                height=300,
                xaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)'),
                yaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)')
            )
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.markdown("#### 📈 Streams Breakdown")
            stream_counts = df['12th_Stream'].value_counts().reset_index()
            stream_counts.columns = ['Stream', 'Count']
            
            fig = px.pie(
                stream_counts,
                values='Count',
                names='Stream',
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig.update_layout(
                font=dict(color='#888888'),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=10, b=10),
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
            
        # Model Training Section
        st.markdown("<hr style='border-color: rgba(255,255,255,0.06);'>", unsafe_allow_html=True)
        st.markdown("#### 🤖 ML Model Training Configuration")
        st.write("You can fit the Random Forest Classification Pipeline using the button below. This will preprocess and train a model on the 500 records.")
        
        train_col1, train_col2 = st.columns([1, 3])
        
        with train_col1:
            if st.button("Train ML Model Pipeline", key="train_btn"):
                with st.spinner("Training Random Forest Classifier..."):
                    try:
                        from src.model import train_and_save_model
                        pipeline, maps = train_and_save_model()
                        st.success("Model trained successfully! Saved to data/model.pkl")
                        st.rerun()
                    except Exception as ex:
                        st.error(f"Error during training: {str(ex)}")
                        
        with train_col2:
            if model is not None:
                st.success("✅ A trained ML pipeline model is currently loaded in the memory.")
                
                # Show top feature importances
                try:
                    # Extract importances
                    importances = model.named_steps['classifier'].feature_importances_
                    # Extract feature names out of the ColumnTransformer
                    feature_names = model.named_steps['preprocessor'].get_feature_names_out()
                    
                    feat_imp_df = pd.DataFrame({
                        'Feature': feature_names,
                        'Importance': importances
                    }).sort_values(by='Importance', ascending=False).head(10)
                    
                    # Clean feature names for readability
                    # e.g., 'num__10th_Percentage' -> '10th Percentage'
                    # 'cat__12th_Stream_PCM' -> 'Stream: PCM'
                    # 'skills__Python' -> 'Skill: Python'
                    def clean_feature_name(n):
                        if n.startswith('num__'):
                            return n.replace('num__', '').replace('_', ' ')
                        elif n.startswith('cat__'):
                            return n.replace('cat__', 'Stream: ').replace('_', ' ')
                        elif n.startswith('skills__'):
                            return n.replace('skills__', 'Skill: ')
                        elif n.startswith('interests__'):
                            return n.replace('interests__', 'Interest: ')
                        return n
                        
                    feat_imp_df['Feature'] = feat_imp_df['Feature'].apply(clean_feature_name)
                    
                    fig = px.bar(
                        feat_imp_df,
                        x='Importance',
                        y='Feature',
                        orientation='h',
                        title='Top 10 Feature Importances in Random Forest Model',
                        color='Importance',
                        color_continuous_scale='purples'
                    )
                    fig.update_layout(
                        font=dict(color='#888888'),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        margin=dict(l=0, r=0, t=40, b=10),
                        height=350,
                        xaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)'),
                        yaxis=dict(gridcolor='rgba(128, 128, 128, 0.2)')
                    )
                    st.plotly_chart(fig, use_container_width=True)
                except Exception as ex:
                    st.info(f"Feature importance rendering skipped: {str(ex)}")
            else:
                st.warning("❌ No model pipeline is currently loaded. Click the train button to fit a model.")
