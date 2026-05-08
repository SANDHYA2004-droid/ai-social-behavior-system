"""
AI Social Behavior System - Streamlit Dashboard
Interactive web interface for user behavior prediction and analysis
"""

import streamlit as st
import pandas as pd
import numpy as np
import requests
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json

# Page configuration
st.set_page_config(
    page_title="AI Social Behavior System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .main { padding: 2rem; }
    .metric-card { background-color: #f0f2f6; padding: 1rem; border-radius: 0.5rem; }
    h1 { color: #0068C9; }
    h2 { color: #0068C9; margin-top: 2rem; }
</style>
""", unsafe_allow_html=True)

# API endpoint
API_URL = "http://localhost:8000"

# Title
st.title("📊 AI Social Behavior System")
st.markdown("Production-grade user behavior prediction and analysis platform")

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_status = st.empty()
    
    # Check API health
    try:
        response = requests.get(f"{API_URL}/health", timeout=2)
        if response.status_code == 200:
            st.success("✅ API Connected")
            api_status.success("API Status: Online")
        else:
            st.warning("⚠️ API Error")
            api_status.warning("API Status: Error")
    except:
        st.error("❌ API Offline")
        api_status.error("API Status: Offline")
    
    st.markdown("---")
    
    # Navigation
    page = st.radio(
        "Select Page:",
        ["Dashboard", "Single Prediction", "Batch Analysis", "Statistics"]
    )

# Main content
if page == "Dashboard":
    st.header("📈 Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Users", "7,534", "+15%")
    with col2:
        st.metric("Avg. Churn Risk", "45.2%", "↑ 2.1%")
    with col3:
        st.metric("Models Loaded", "2/2", "✅")
    
    st.markdown("---")
    
    # Risk distribution
    st.subheader("Risk Distribution")
    
    risk_data = {
        "Risk Level": ["HIGH", "MEDIUM", "LOW"],
        "Users": [1024, 3408, 3102],
        "Percentage": [13.6, 45.2, 41.2]
    }
    
    fig = px.pie(
        values=risk_data["Users"],
        names=risk_data["Risk Level"],
        color=risk_data["Risk Level"],
        color_discrete_map={"HIGH": "#EF553B", "MEDIUM": "#FFA15A", "LOW": "#00CC96"},
        title="User Distribution by Risk Level"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Behavior States")
        state_data = {
            "State": ["HIGHLY_ENGAGED", "ACTIVE", "DECLINING", "AT_RISK", "CHURNED"],
            "Count": [450, 3200, 1800, 1500, 584]
        }
        fig = px.bar(
            x=state_data["State"],
            y=state_data["Count"],
            title="User Distribution by Behavior State",
            labels={"x": "Behavior State", "y": "Number of Users"}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Engagement Score Distribution")
        engagement_data = np.random.beta(7, 2, 1000)  # Sample distribution
        fig = px.histogram(
            x=engagement_data,
            nbins=30,
            title="Engagement Score Distribution",
            labels={"x": "Engagement Score", "count": "Number of Users"}
        )
        st.plotly_chart(fig, use_container_width=True)


elif page == "Single Prediction":
    st.header("🎯 Single User Prediction")
    
    with st.form("prediction_form"):
        st.subheader("User Information")
        
        col1, col2 = st.columns(2)
        with col1:
            user_id = st.number_input("User ID", min_value=1, value=1)
            watch_time = st.number_input("Watch Time (minutes)", min_value=0.0, value=120.5)
            scroll_count = st.number_input("Scroll Count", min_value=0, value=450)
            likes = st.number_input("Likes", min_value=0, value=15)
        
        with col2:
            dislikes = st.number_input("Dislikes", min_value=0, value=2)
            session_duration = st.number_input("Session Duration (minutes)", min_value=0.0, value=25.3)
            days_active = st.number_input("Days Active", min_value=0, value=45)
            engagement_score = st.slider("Engagement Score", 0.0, 1.0, 0.75)
        
        col1, col2 = st.columns(2)
        with col1:
            content_category = st.selectbox("Content Category", ["tech", "sports", "entertainment", "news", "other"])
        with col2:
            time_gap = st.number_input("Time Gap Between Sessions (days)", min_value=0.0, value=1.5)
        
        submit = st.form_submit_button("🔍 Get Prediction", use_container_width=True)
    
    if submit:
        try:
            with st.spinner("Processing prediction..."):
                payload = {
                    "user_id": int(user_id),
                    "watch_time": float(watch_time),
                    "scroll_count": int(scroll_count),
                    "likes": int(likes),
                    "dislikes": int(dislikes),
                    "session_duration": float(session_duration),
                    "days_active": int(days_active),
                    "engagement_score": float(engagement_score),
                    "content_category": content_category,
                    "time_gap_between_sessions": float(time_gap)
                }
                
                response = requests.post(f"{API_URL}/predict", json=payload)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    st.success("✅ Prediction Complete")
                    st.markdown("---")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Churn Probability", f"{result['churn_probability']:.1%}")
                    with col2:
                        st.metric("Behavior State", result['behavior_state'])
                    with col3:
                        st.metric("Risk Level", result['risk_level'])
                    
                    st.markdown("---")
                    st.subheader("Recommendation")
                    st.info(f"📋 {result['recommendation']}")
                    
                    # Detailed metrics
                    st.subheader("Detailed Analysis")
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Engagement Drop Probability", f"{result['engagement_drop_probability']:.1%}")
                    with col2:
                        st.metric("Risk Score", f"{result['risk_score']:.3f}")
                    
                    # Visualization
                    fig = go.Figure(data=[
                        go.Bar(
                            x=["Churn Risk", "Engagement Risk"],
                            y=[result['churn_probability'], result['engagement_drop_probability']],
                            marker_color=['#EF553B', '#FFA15A'],
                            text=[f"{result['churn_probability']:.1%}", f"{result['engagement_drop_probability']:.1%}"],
                            textposition="outside"
                        )
                    ])
                    fig.update_layout(
                        title="Risk Metrics Comparison",
                        yaxis_title="Probability",
                        height=400
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error(f"API Error: {response.status_code}")
        except Exception as e:
            st.error(f"Error: {str(e)}")


elif page == "Batch Analysis":
    st.header("📁 Batch Analysis")
    
    st.markdown("""
    Upload a CSV file with the following columns:
    - user_id
    - watch_time
    - scroll_count
    - likes
    - dislikes
    - session_duration
    - days_active
    - engagement_score
    - content_category
    - time_gap_between_sessions
    """)
    
    uploaded_file = st.file_uploader("Choose CSV file", type="csv")
    
    if uploaded_file:
        try:
            df = pd.read_csv(uploaded_file)
            st.write(f"✅ Loaded {len(df)} records")
            
            if st.button("🚀 Process Batch", use_container_width=True):
                with st.spinner("Processing batch predictions..."):
                    files = {'file': uploaded_file.getvalue()}
                    response = requests.post(f"{API_URL}/batch-predict", files={'file': uploaded_file})
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        st.success(f"✅ Processed {result['records_processed']} users")
                        
                        # Display results
                        results_df = pd.DataFrame(result['predictions'])
                        st.dataframe(results_df, use_container_width=True)
                        
                        # Risk statistics
                        col1, col2, col3 = st.columns(3)
                        high_risk = len(results_df[results_df['risk_level'] == 'HIGH'])
                        medium_risk = len(results_df[results_df['risk_level'] == 'MEDIUM'])
                        low_risk = len(results_df[results_df['risk_level'] == 'LOW'])
                        
                        with col1:
                            st.metric("HIGH Risk", high_risk, f"{high_risk/len(results_df)*100:.1f}%")
                        with col2:
                            st.metric("MEDIUM Risk", medium_risk, f"{medium_risk/len(results_df)*100:.1f}%")
                        with col3:
                            st.metric("LOW Risk", low_risk, f"{low_risk/len(results_df)*100:.1f}%")
                        
                        # Download results
                        csv = results_df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Results as CSV",
                            data=csv,
                            file_name=f"predictions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                            mime="text/csv"
                        )
                    else:
                        st.error(f"API Error: {response.status_code}")
        except Exception as e:
            st.error(f"Error: {str(e)}")


elif page == "Statistics":
    st.header("📊 System Statistics")
    
    try:
        response = requests.get(f"{API_URL}/stats")
        if response.status_code == 200:
            stats = response.json()
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Users", f"{stats['total_users']:,}")
            with col2:
                st.metric("Total Features", stats['total_features'])
            with col3:
                st.metric("Models Available", f"{sum(stats['models_available'].values())}/2")
            
            st.markdown("---")
            
            st.subheader("Model Status")
            for model_name, available in stats['models_available'].items():
                status = "✅ Available" if available else "❌ Not Available"
                st.write(f"{model_name}: {status}")
            
            st.markdown("---")
            
            st.subheader("System Information")
            st.info(f"""
            - **API Endpoint**: {API_URL}
            - **Project Root**: D:\\AI-Social-Behavior-System
            - **Dataset**: synthetic_user_behavior.csv
            - **Last Updated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """)
    except Exception as e:
        st.error(f"Error loading statistics: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; font-size: small;'>
    AI Social Behavior System v1.0.0 | Production-Grade Platform | D-Drive Optimized
</div>
""", unsafe_allow_html=True)
