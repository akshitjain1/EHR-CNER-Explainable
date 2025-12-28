import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import os

from utils.deidentify import deidentify_text
from models.ner_model import ClinicalNER
from utils.explain import highlight_entities, get_entity_summary
from utils.visualize import (
    plot_entity_distribution, 
    plot_confidence_distribution,
    plot_entity_confidence_by_type
)
from utils.evaluator import evaluate_model
import config

# Page config
st.set_page_config(
    page_title="Explainable Clinical Entity Recognition",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: #f0f2f6;
        border-radius: 4px 4px 0 0;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stTabs [aria-selected="true"] {
        background-color: #4ECDC4;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🩺 Explainable Clinical Entity Recognition</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">De-identified EHR Analysis with AI Explainability</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    confidence_threshold = st.slider(
        "Confidence Threshold",
        min_value=0.0,
        max_value=1.0,
        value=float(config.CONFIDENCE_THRESHOLD),
        step=0.05,
        help="Minimum confidence score for entity detection"
    )
    
    st.markdown("---")
    st.header("📊 Model Information")
    st.info(f"**Model:** {config.MODEL_NAME}")
    st.info(f"**Task:** Named Entity Recognition (NER)")
    
    st.markdown("---")
    st.header("🎨 Entity Types")
    for entity_type, color in config.ENTITY_COLORS.items():
        if entity_type != "DEFAULT":
            st.markdown(f'<div style="background-color: {color}; padding: 5px; margin: 5px 0; border-radius: 3px; color: white; font-weight: bold;">{entity_type}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    if st.button("🔬 Run Model Evaluation"):
        with st.spinner("Evaluating model..."):
            metrics = evaluate_model(config.TEST_CASES_PATH)
            if "error" not in metrics:
                st.success("Evaluation Complete!")
                st.metric("Accuracy", f"{metrics['accuracy']:.1%}")
                st.metric("Precision", f"{metrics['precision']:.1%}")
                st.metric("Recall", f"{metrics['recall']:.1%}")
                st.metric("F1 Score", f"{metrics['f1_score']:.1%}")
            else:
                st.error(f"Evaluation failed: {metrics['error']}")

# Main content
tab1, tab2, tab3 = st.tabs(["📝 Analysis", "📊 Visualizations", "📈 Statistics"])

with tab1:
    # Load sample text
    try:
        with open(config.SAMPLE_EHR_PATH, "r") as f:
            sample_text = f.read()
    except FileNotFoundError:
        sample_text = "Sample EHR text not found. Please enter your clinical text below."
    
    # Input area
    st.subheader("📄 Input Clinical Note")
    input_text = st.text_area(
        "Enter or edit clinical text:",
        value=sample_text,
        height=200
    )
    
    col1, col2, col3 = st.columns([1, 1, 3])
    with col1:
        analyze_btn = st.button("🔍 Analyze Clinical Note", type="primary", use_container_width=True)
    with col2:
        clear_btn = st.button("🗑️ Clear", use_container_width=True)
    
    if clear_btn:
        st.rerun()
    
    # Process button
    if analyze_btn and input_text.strip():
        with st.spinner("🔄 Processing clinical note..."):
            try:
                # De-identification
                masked_text = deidentify_text(input_text)
                
                # NER
                ner = ClinicalNER()
                entities = ner.extract_entities(masked_text)
                filtered_entities = [e for e in entities if e["confidence"] >= confidence_threshold]
                
                # Store in session state for other tabs
                st.session_state['entities'] = filtered_entities
                st.session_state['masked_text'] = masked_text
                
                # Display results in columns
                col_left, col_right = st.columns([1, 1])
                
                with col_left:
                    st.subheader("🔒 De-identified Text")
                    st.text_area("Protected Health Information (PHI) has been masked:", 
                                masked_text, height=200, disabled=True)
                
                with col_right:
                    st.subheader("📊 Quick Stats")
                    
                    # Metrics row
                    metric_col1, metric_col2, metric_col3 = st.columns(3)
                    with metric_col1:
                        st.metric("Total Entities", len(filtered_entities))
                    with metric_col2:
                        avg_conf = sum(e['confidence'] for e in filtered_entities) / len(filtered_entities) if filtered_entities else 0
                        st.metric("Avg Confidence", f"{avg_conf:.2%}")
                    with metric_col3:
                        unique_types = len(set(e['label'] for e in filtered_entities))
                        st.metric("Entity Types", unique_types)
                
                # Entity table
                if filtered_entities:
                    st.subheader("🧠 Extracted Clinical Entities")
                    df = pd.DataFrame(filtered_entities)
                    
                    # Format confidence as percentage
                    df['confidence'] = df['confidence'].apply(lambda x: f"{x:.1%}")
                    
                    # Add color coding to the table
                    st.dataframe(
                        df,
                        use_container_width=True,
                        hide_index=True,
                        column_config={
                            "text": st.column_config.TextColumn("Entity", width="medium"),
                            "label": st.column_config.TextColumn("Type", width="medium"),
                            "confidence": st.column_config.TextColumn("Confidence", width="small")
                        }
                    )
                    
                    # Download button
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download Entities as CSV",
                        data=csv,
                        file_name="clinical_entities.csv",
                        mime="text/csv"
                    )
                else:
                    st.warning("⚠️ No clinical entities detected with the current confidence threshold.")
                
                # Explainability
                st.subheader("🎨 Highlighted Text with Explainability")
                st.markdown("*Entities are color-coded by type with confidence indicators*")
                explained_text = highlight_entities(masked_text, filtered_entities)
                st.markdown(explained_text, unsafe_allow_html=True)
                
                # Entity summary
                if filtered_entities:
                    summary = get_entity_summary(filtered_entities)
                    st.subheader("📋 Entity Summary by Type")
                    summary_cols = st.columns(len(summary))
                    for idx, (entity_type, count) in enumerate(summary.items()):
                        with summary_cols[idx]:
                            st.metric(entity_type, count)
                
            except Exception as e:
                st.error(f"❌ Error during analysis: {str(e)}")
                st.exception(e)

with tab2:
    st.header("📊 Visual Analytics")
    
    if 'entities' in st.session_state and st.session_state['entities']:
        entities = st.session_state['entities']
        
        # Two columns for plots
        viz_col1, viz_col2 = st.columns(2)
        
        with viz_col1:
            st.subheader("Entity Type Distribution")
            fig1 = plot_entity_distribution(entities)
            if fig1:
                st.pyplot(fig1)
                plt.close()
        
        with viz_col2:
            st.subheader("Confidence Score Distribution")
            fig2 = plot_confidence_distribution(entities)
            if fig2:
                st.pyplot(fig2)
                plt.close()
        
        # Full width plot
        st.subheader("Confidence by Entity Type")
        fig3 = plot_entity_confidence_by_type(entities)
        if fig3:
            st.pyplot(fig3)
            plt.close()
            
    else:
        st.info("👈 Please analyze a clinical note in the Analysis tab first to see visualizations.")

with tab3:
    st.header("📈 Advanced Statistics")
    
    if 'entities' in st.session_state and st.session_state['entities']:
        entities = st.session_state['entities']
        
        # Create detailed statistics
        df_stats = pd.DataFrame(entities)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Descriptive Statistics")
            st.write("**Confidence Scores:**")
            st.dataframe(df_stats['confidence'].describe().to_frame(), use_container_width=True)
            
            st.write("**Entity Type Counts:**")
            entity_counts = df_stats['label'].value_counts().to_frame()
            entity_counts.columns = ['Count']
            st.dataframe(entity_counts, use_container_width=True)
        
        with col2:
            st.subheader("🎯 Confidence Breakdown")
            
            high_conf = len([e for e in entities if e['confidence'] >= 0.9])
            med_conf = len([e for e in entities if 0.75 <= e['confidence'] < 0.9])
            low_conf = len([e for e in entities if e['confidence'] < 0.75])
            
            st.metric("High Confidence (≥0.9) 🟢", high_conf)
            st.metric("Medium Confidence (0.75-0.9) 🟡", med_conf)
            st.metric("Lower Confidence (<0.75) 🟠", low_conf)
            
            # Create pie chart
            fig, ax = plt.subplots(figsize=(6, 6))
            sizes = [high_conf, med_conf, low_conf]
            labels = ['High (≥0.9)', 'Medium (0.75-0.9)', 'Lower (<0.75)']
            colors = ['#2ECC71', '#F39C12', '#E74C3C']
            
            if sum(sizes) > 0:
                ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
                      startangle=90, textprops={'fontweight': 'bold'})
                ax.set_title("Confidence Level Distribution", fontweight='bold')
                st.pyplot(fig)
                plt.close()
        
        # Top entities by confidence
        st.subheader("🏆 Top Entities by Confidence")
        top_entities = sorted(entities, key=lambda x: x['confidence'], reverse=True)[:10]
        top_df = pd.DataFrame(top_entities)
        top_df['confidence'] = top_df['confidence'].apply(lambda x: f"{x:.1%}")
        st.dataframe(top_df, use_container_width=True, hide_index=True)
        
    else:
        st.info("👈 Please analyze a clinical note in the Analysis tab first to see statistics.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p><strong>EHR Clinical Entity Recognition System</strong></p>
    <p>Built with Streamlit • Powered by Transformers • Privacy-Preserving AI</p>
</div>
""", unsafe_allow_html=True)
