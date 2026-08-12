import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from data.mock_data import get_mock_governance_data, get_governance_report

# Page configuration - must be first Streamlit command
st.set_page_config(
    page_title="Aegis AI Governance",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS with enhanced colors
st.markdown("""
<style>
    /* Main background and text */
    .stApp {
        background-color: #f0f4f8;
    }
    
    .main-header {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #1a237e, #0d47a1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        padding: 1rem 0;
        letter-spacing: -0.5px;
    }
    
    .sub-header {
        font-size: 1.3rem;
        color: #455a64;
        margin-bottom: 2rem;
        font-weight: 400;
        border-bottom: 3px solid #1a237e;
        padding-bottom: 0.5rem;
        display: inline-block;
    }
    
    /* Metric Cards with vibrant colors */
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        margin-bottom: 1rem;
        border-left: 5px solid #1a237e;
        transition: transform 0.2s;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(0,0,0,0.12);
    }
    
    .metric-card-blue {
        border-left-color: #1a237e;
    }
    
    .metric-card-green {
        border-left-color: #00c853;
    }
    
    .metric-card-orange {
        border-left-color: #ff6d00;
    }
    
    .metric-card-red {
        border-left-color: #d50000;
    }
    
    .metric-card-purple {
        border-left-color: #7c4dff;
    }
    
    .metric-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1a237e;
        letter-spacing: -0.5px;
    }
    
    .metric-value-green {
        color: #00c853;
    }
    
    .metric-value-orange {
        color: #ff6d00;
    }
    
    .metric-value-red {
        color: #d50000;
    }
    
    .metric-value-purple {
        color: #7c4dff;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #546e7a;
        margin-top: 0.25rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Status colors */
    .status-complete {
        color: #00c853;
        font-weight: 700;
        background: #e8f5e9;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    .status-partial {
        color: #ff6d00;
        font-weight: 700;
        background: #fff3e0;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    .status-missing {
        color: #d50000;
        font-weight: 700;
        background: #ffebee;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    /* Priority colors */
    .priority-high {
        color: #d50000;
        font-weight: 700;
        background: #ffebee;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    .priority-medium {
        color: #ff6d00;
        font-weight: 700;
        background: #fff3e0;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    .priority-low {
        color: #00c853;
        font-weight: 700;
        background: #e8f5e9;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    /* Section cards */
    .section-card {
        background: white;
        border-radius: 12px;
        padding: 1.8rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
        margin-bottom: 1.8rem;
        border: 1px solid rgba(26, 35, 126, 0.08);
    }
    
    .section-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #1a237e;
        margin-bottom: 1.2rem;
        border-bottom: 2px solid #e8eaf6;
        padding-bottom: 0.8rem;
        letter-spacing: -0.3px;
    }
    
    /* Action items */
    .action-item {
        padding: 1rem;
        border-left: 4px solid #1a237e;
        background: #f8f9fa;
        margin-bottom: 0.8rem;
        border-radius: 8px;
        transition: all 0.2s;
    }
    
    .action-item:hover {
        background: #e8eaf6;
        transform: translateX(5px);
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    .action-item-high {
        border-left-color: #d50000;
        background: #ffebee;
    }
    
    .action-item-medium {
        border-left-color: #ff6d00;
        background: #fff3e0;
    }
    
    .action-item-low {
        border-left-color: #00c853;
        background: #e8f5e9;
    }
    
    /* Sidebar styling - UPDATED with better colors */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d47a1 0%, #1a237e 50%, #283593 100%);
    }
    
    section[data-testid="stSidebar"] .css-1d391kg {
        background: transparent;
    }
    
    /* Sidebar title styling - UPDATED */
    .sidebar-title {
        text-align: center;
        padding: 1.5rem 0;
        background: rgba(255, 255, 255, 0.15);
        border-radius: 12px;
        margin-bottom: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .sidebar-title h1 {
        color: #ffffff;
        margin: 0;
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -1px;
        text-shadow: 0 2px 10px rgba(0,0,0,0.2);
        display: block;
    }
    
    .sidebar-title p {
        color: #90caf9;
        margin: 0.2rem 0 0 0;
        font-size: 0.95rem;
        font-weight: 400;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    
    /* Sidebar button styling */
    section[data-testid="stSidebar"] .stButton > button {
        background: rgba(255, 255, 255, 0.1);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 8px;
        padding: 0.6rem 1rem;
        font-weight: 500;
        transition: all 0.3s;
        width: 100%;
        text-align: left;
        font-size: 0.95rem;
    }
    
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(255, 255, 255, 0.2);
        border-color: rgba(255, 255, 255, 0.3);
        transform: translateX(5px);
    }
    
    section[data-testid="stSidebar"] .stButton > button:active {
        background: rgba(255, 255, 255, 0.3);
    }
    
    /* Sidebar divider */
    section[data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.1);
        margin: 0.5rem 0;
    }
    
    /* Sidebar version info */
    .sidebar-version {
        padding: 1rem 0;
        text-align: center;
    }
    
    .sidebar-version-inner {
        background: rgba(255, 255, 255, 0.08);
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .sidebar-version-inner div {
        color: rgba(255, 255, 255, 0.7);
        font-size: 0.8rem;
        font-weight: 300;
        line-height: 1.6;
    }
    
    .sidebar-version-inner .highlight {
        color: #90caf9;
        font-weight: 400;
    }
    
    /* Button styling - main area */
    .stButton > button {
        background: linear-gradient(135deg, #1a237e, #0d47a1);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: all 0.3s;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(26, 35, 126, 0.3);
        background: linear-gradient(135deg, #0d47a1, #1a237e);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: #f8f9fa;
        border-radius: 8px;
        font-weight: 600;
        color: #1a237e;
    }
    
    .streamlit-expanderHeader:hover {
        background: #e8eaf6;
    }
    
    /* Dataframe styling */
    .dataframe {
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Input fields */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 2px solid #e8eaf6;
        padding: 0.5rem 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #1a237e;
        box-shadow: 0 0 0 3px rgba(26, 35, 126, 0.1);
    }
    
    /* Select boxes */
    .stSelectbox > div > div {
        border-radius: 8px;
        border: 2px solid #e8eaf6;
    }
    
    /* Audit trail styling */
    .audit-item {
        display: flex;
        padding: 0.8rem;
        border-bottom: 1px solid #e8eaf6;
        transition: all 0.2s;
    }
    
    .audit-item:hover {
        background: #f5f5f5;
    }
    
    .audit-timestamp {
        min-width: 150px;
        font-weight: 600;
        color: #1a237e;
    }
    
    .audit-action {
        flex: 1;
        font-weight: 500;
    }
    
    .audit-detail {
        min-width: 200px;
        color: #455a64;
    }
    
    .audit-user {
        min-width: 100px;
        color: #455a64;
    }
    
    /* Badge styling */
    .badge {
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.8rem;
        display: inline-block;
    }
    
    .badge-success {
        background: #e8f5e9;
        color: #00c853;
    }
    
    .badge-warning {
        background: #fff3e0;
        color: #ff6d00;
    }
    
    .badge-danger {
        background: #ffebee;
        color: #d50000;
    }
    
    /* Gap items */
    .gap-item {
        padding: 1rem;
        border-left: 4px solid;
        background: #f8f9fa;
        margin-bottom: 0.8rem;
        border-radius: 8px;
        transition: all 0.2s;
    }
    
    .gap-item:hover {
        transform: translateX(5px);
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    .gap-high {
        border-left-color: #d50000;
        background: #ffebee;
    }
    
    .gap-medium {
        border-left-color: #ff6d00;
        background: #fff3e0;
    }
    
    .gap-low {
        border-left-color: #00c853;
        background: #e8f5e9;
    }
    
    /* Report styling - FIXED */
    .report-container {
        background: linear-gradient(135deg, #f8f9fa, #ffffff);
        padding: 2rem;
        border-radius: 12px;
        border: 2px solid #e8eaf6;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
    }
    
    .report-header {
        color: #1a237e;
        border-bottom: 3px solid #1a237e;
        padding-bottom: 0.5rem;
        margin-bottom: 1.5rem;
    }
    
    /* Report content styling - FIXED */
    .report-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1.5rem;
        margin: 1.5rem 0;
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 8px;
    }
    
    .report-summary-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .report-summary-item {
        padding: 0.8rem;
        border-radius: 8px;
        text-align: center;
    }
    
    .report-summary-total {
        background: #f8f9fa;
    }
    
    .report-summary-complete {
        background: #e8f5e9;
    }
    
    .report-summary-partial {
        background: #fff3e0;
    }
    
    .report-summary-missing {
        background: #ffebee;
    }
    
    .report-action-item {
        padding: 0.8rem;
        border-left: 4px solid;
        background: #f8f9fa;
        margin-bottom: 0.5rem;
        border-radius: 4px;
    }
    
    .report-recommendations {
        background: #e8eaf6;
        padding: 1.5rem;
        border-radius: 8px;
    }
    
    /* Report text styling */
    .report-text {
        color: #1a237e;
        font-weight: 500;
    }
    
    .report-value {
        color: #455a64;
        font-weight: 400;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data' not in st.session_state:
    st.session_state.data = get_mock_governance_data()
if 'page' not in st.session_state:
    st.session_state.page = 'Overview'
if 'selected_control' not in st.session_state:
    st.session_state.selected_control = None
if 'report_generated' not in st.session_state:
    st.session_state.report_generated = False

def show_overview():
    """Display the main overview dashboard"""
    data = st.session_state.data
    
    # Header
    st.markdown('<div class="main-header">Aegis AI Governance</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">AI Governance & Audit Readiness</div>', unsafe_allow_html=True)
    
    # Key metrics row with vibrant colors
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card metric-card-blue">
            <div class="metric-value">{data['governance_score']}%</div>
            <div class="metric-label">Overall Governance Score</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card metric-card-purple">
            <div class="metric-value metric-value-purple">{data['total_controls']}</div>
            <div class="metric-label">Total Controls</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card metric-card-green">
            <div class="metric-value metric-value-green">{data['complete_controls']}</div>
            <div class="metric-label">Complete Controls</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card metric-card-orange">
            <div class="metric-value metric-value-orange">{data['partial_controls']}</div>
            <div class="metric-label">Partial Controls</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown(f"""
        <div class="metric-card metric-card-red">
            <div class="metric-value metric-value-red">{data['missing_controls']}</div>
            <div class="metric-label">Missing Controls</div>
        </div>
        """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Risk Distribution Chart
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Risk Distribution</div>', unsafe_allow_html=True)
        
        risk_data = pd.DataFrame({
            'Risk Level': ['High', 'Medium', 'Low'],
            'Count': [
                data['high_risk_items'],
                data['medium_risk_items'],
                data['low_risk_items']
            ],
            'Color': ['#d50000', '#ff6d00', '#00c853']
        })
        
        fig = px.bar(
            risk_data,
            x='Risk Level',
            y='Count',
            color='Risk Level',
            color_discrete_map={'High': '#d50000', 'Medium': '#ff6d00', 'Low': '#00c853'},
            text='Count'
        )
        fig.update_layout(
            showlegend=False,
            height=350,
            margin=dict(l=0, r=0, t=0, b=0),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14)
        )
        fig.update_traces(textposition='outside', textfont=dict(size=16))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        # Status Distribution
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Control Status</div>', unsafe_allow_html=True)
        
        status_data = pd.DataFrame({
            'Status': ['Complete', 'Partial', 'Missing'],
            'Count': [
                data['complete_controls'],
                data['partial_controls'],
                data['missing_controls']
            ],
            'Color': ['#00c853', '#ff6d00', '#d50000']
        })
        
        fig = go.Figure(data=[go.Pie(
            labels=status_data['Status'],
            values=status_data['Count'],
            marker=dict(colors=['#00c853', '#ff6d00', '#d50000']),
            textinfo='label+percent',
            textposition='auto',
            textfont=dict(size=14),
            showlegend=False
        )])
        fig.update_layout(
            height=350,
            margin=dict(l=0, r=0, t=0, b=0),
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Priority Actions
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Priority Actions</div>', unsafe_allow_html=True)
    
    for action in data['priority_actions']:
        priority_class = 'action-item-high' if action['risk_priority'] == 'High' else 'action-item-medium' if action['risk_priority'] == 'Medium' else 'action-item-low'
        status_class = 'status-missing' if action['status'] == 'Missing' else 'status-partial'
        priority_class_text = 'priority-high' if action['risk_priority'] == 'High' else 'priority-medium' if action['risk_priority'] == 'Medium' else 'priority-low'
        
        st.markdown(f"""
        <div class="action-item {priority_class}">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <strong style="font-size: 1.1rem; color: #1a237e;">{action['control_name']}</strong>
                <div>
                    <span class="{priority_class_text}">Risk: {action['risk_priority']}</span>
                    <span style="margin-left: 0.8rem;" class="{status_class}">Status: {action['status']}</span>
                </div>
            </div>
            <div style="margin-top: 0.5rem; font-size: 0.95rem; color: #455a64;">{action['requirement'][:120]}...</div>
        </div>
        """, unsafe_allow_html=True)

def show_ai_system():
    """Display the AI System configuration page"""
    data = st.session_state.data
    info = data['system_info']
    
    st.markdown('<div class="main-header">AI System Configuration</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Define and manage AI system details</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-title">System Information</div>', unsafe_allow_html=True)
            
            st.text_input("System Name", value=info['system_name'], disabled=True)
            st.text_input("Business Owner", value=info['business_owner'], disabled=True)
            st.text_input("AI Use Case", value=info['ai_use_case'], disabled=True)
            st.text_input("Model/Provider", value=info['model_provider'], disabled=True)
            st.text_input("Model Version", value=info['model_version'], disabled=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        with st.container():
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-title">Deployment Details</div>', unsafe_allow_html=True)
            
            st.text_area("Data Sources", value=info['data_sources'], disabled=True, height=68)
            st.text_area("Intended Users", value=info['intended_users'], disabled=True, height=68)
            st.text_area("AI Outputs", value=info['ai_outputs'], disabled=True, height=68)
            st.text_input("Deployment Environment", value=info['deployment_environment'], disabled=True)
            
            # Risk Level with visual indicator
            risk_color = {
                'High': '#d50000',
                'Medium': '#ff6d00',
                'Low': '#00c853'
            }[info['risk_level']]
            
            st.markdown(f"""
            <div style="padding: 0.8rem; background: linear-gradient(135deg, #f8f9fa, #ffffff); border-radius: 8px; margin-top: 0.5rem; border: 2px solid {risk_color};">
                <span style="font-weight: 700; color: #1a237e;">Risk Level: </span>
                <span style="color: {risk_color}; font-weight: 800; font-size: 1.1rem;">{info['risk_level']}</span>
            </div>
            """, unsafe_allow_html=True)
            
            st.text_input("Last Assessment", value=info['last_assessment'], disabled=True)
            st.markdown('</div>', unsafe_allow_html=True)

def show_controls():
    """Display the Controls page"""
    data = st.session_state.data
    controls_df = data['controls_df']
    
    st.markdown('<div class="main-header">Governance Controls</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Manage AI governance controls and requirements</div>', unsafe_allow_html=True)
    
    # Summary metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Controls", len(controls_df))
    with col2:
        complete = len(controls_df[controls_df['status'] == 'Complete'])
        st.metric("Complete", complete, delta=f"{complete/len(controls_df)*100:.0f}%", delta_color="normal")
    with col3:
        missing = len(controls_df[controls_df['status'] == 'Missing'])
        st.metric("Missing", missing, delta=f"-{missing/len(controls_df)*100:.0f}%", delta_color="inverse")
    
    # Search and filter
    col1, col2 = st.columns([2, 1])
    with col1:
        search = st.text_input("Search Controls", placeholder="Type control name or requirement...")
    with col2:
        filter_status = st.selectbox(
            "Filter by Status",
            ["All", "Complete", "Partial", "Missing"]
        )
    
    # Filter data
    filtered_df = controls_df.copy()
    if search:
        filtered_df = filtered_df[
            filtered_df['control_name'].str.contains(search, case=False, na=False) |
            filtered_df['requirement'].str.contains(search, case=False, na=False)
        ]
    if filter_status != "All":
        filtered_df = filtered_df[filtered_df['status'] == filter_status]
    
    # Display controls with enhanced styling
    for idx, row in filtered_df.iterrows():
        status_color = {
            'Complete': '#00c853',
            'Partial': '#ff6d00',
            'Missing': '#d50000'
        }[row['status']]
        
        priority_color = {
            'High': '#d50000',
            'Medium': '#ff6d00',
            'Low': '#00c853'
        }[row['risk_priority']]
        
        status_badge = 'badge-success' if row['status'] == 'Complete' else 'badge-warning' if row['status'] == 'Partial' else 'badge-danger'
        
        with st.expander(f"{row['control_name']} - {row['status']}"):
            st.markdown(f"""
            <div style="padding: 0.8rem 0;">
                <p style="font-size: 1rem;"><strong>Requirement:</strong> {row['requirement']}</p>
                <div style="display: flex; gap: 2rem; flex-wrap: wrap; margin-top: 0.5rem;">
                    <div>
                        <span class="badge {status_badge}" style="font-size: 0.9rem;">
                            Status: {row['status']}
                        </span>
                    </div>
                    <div>
                        <span class="badge" style="background: #f8f9fa; color: {priority_color}; border: 2px solid {priority_color}; font-size: 0.9rem;">
                            Risk Priority: {row['risk_priority']}
                        </span>
                    </div>
                    <div>
                        <span class="badge" style="background: #e8eaf6; color: #1a237e; font-size: 0.9rem;">
                            Evidence Items: {row['evidence_count']}
                        </span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if row['status'] == 'Missing':
                st.warning("This control requires immediate attention and documentation")
            elif row['status'] == 'Partial':
                st.info("Additional evidence is needed to complete this control")

def show_evidence():
    """Display the Evidence page"""
    data = st.session_state.data
    evidence_df = data['evidence_df']
    controls_df = data['controls_df']
    
    st.markdown('<div class="main-header">Evidence Repository</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Track and manage governance evidence</div>', unsafe_allow_html=True)
    
    # Summary metrics
    col1, col2, col3 = st.columns(3)
    required = len(controls_df)
    available = len(evidence_df[evidence_df['status'] == 'Available'])
    missing = required - available
    
    with col1:
        st.metric("Required Evidence", required)
    with col2:
        st.metric("Available", available, delta=f"{available/required*100:.0f}%", delta_color="normal")
    with col3:
        st.metric("Missing", missing, delta=f"-{missing/required*100:.0f}%", delta_color="inverse")
    
    # Display evidence table
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Evidence Items</div>', unsafe_allow_html=True)
    
    # Format for display
    display_df = evidence_df[['evidence_name', 'control_name', 'status', 'date', 'owner', 'notes']].copy()
    display_df = display_df.rename(columns={
        'evidence_name': 'Evidence Name',
        'control_name': 'Related Control',
        'status': 'Status',
        'date': 'Date',
        'owner': 'Owner',
        'notes': 'Notes'
    })
    
    # Add status color coding
    def color_status(val):
        if val == 'Available':
            return 'background-color: #e8f5e9; color: #00c853; font-weight: 600;'
        elif val == 'Partial':
            return 'background-color: #fff3e0; color: #ff6d00; font-weight: 600;'
        return ''
    
    st.dataframe(
        display_df.style.applymap(color_status, subset=['Status']),
        use_container_width=True,
        hide_index=True,
        height=400
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Add evidence form (simplified)
    with st.expander("Add New Evidence", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            evidence_name = st.text_input("Evidence Name")
            control_id = st.selectbox(
                "Related Control",
                controls_df['control_name'].tolist()
            )
        with col2:
            evidence_status = st.selectbox("Status", ["Available", "Partial"])
            owner = st.text_input("Owner")
        
        notes = st.text_area("Notes")
        
        if st.button("Add Evidence Record", type="primary", use_container_width=True):
            st.success("Evidence record added successfully (simulated)")

def show_gaps():
    """Display the Gaps and Actions page"""
    data = st.session_state.data
    controls_df = data['controls_df']
    
    st.markdown('<div class="main-header">Gaps and Actions</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Identify compliance gaps and prioritize remediation actions</div>', unsafe_allow_html=True)
    
    # Identify gaps
    gaps = controls_df[controls_df['status'].isin(['Missing', 'Partial'])].copy()
    
    # Summary
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Gaps", len(gaps))
    with col2:
        high_gaps = len(gaps[gaps['risk_priority'] == 'High'])
        st.metric("High Priority Gaps", high_gaps, delta="Critical", delta_color="inverse")
    with col3:
        med_gaps = len(gaps[gaps['risk_priority'] == 'Medium'])
        st.metric("Medium Priority Gaps", med_gaps)
    
    if len(gaps) == 0:
        st.success("No gaps identified. All controls are complete!")
    else:
        # Group by priority
        for priority in ['High', 'Medium', 'Low']:
            priority_gaps = gaps[gaps['risk_priority'] == priority]
            if len(priority_gaps) > 0:
                priority_color = {
                    'High': '#d50000',
                    'Medium': '#ff6d00',
                    'Low': '#00c853'
                }[priority]
                
                gap_class = 'gap-high' if priority == 'High' else 'gap-medium' if priority == 'Medium' else 'gap-low'
                
                st.markdown(f"""
                <div style="margin-top: 1.5rem;">
                    <h3 style="color: {priority_color}; font-weight: 700;">{priority} Priority Gaps ({len(priority_gaps)})</h3>
                </div>
                """, unsafe_allow_html=True)
                
                for _, gap in priority_gaps.iterrows():
                    status_icon = 'Missing' if gap['status'] == 'Missing' else 'Partial'
                    action_text = 'Define and document control' if gap['status'] == 'Missing' else 'Complete documentation and evidence'
                    
                    st.markdown(f"""
                    <div class="gap-item {gap_class}">
                        <h4 style="margin: 0; color: #1a237e;">{gap['control_name']}</h4>
                        <p style="margin: 0.5rem 0; color: #455a64; font-size: 0.95rem;">{gap['requirement']}</p>
                        <div style="display: flex; gap: 2rem; flex-wrap: wrap; margin-top: 0.5rem;">
                            <span style="color: #d50000; font-weight: 600;">Status: {status_icon}</span>
                            <span style="color: #1a237e; font-weight: 600;">Action Required: {action_text}</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

def show_audit_trail():
    """Display the Audit Trail page"""
    data = st.session_state.data
    audit_df = data['audit_df']
    
    st.markdown('<div class="main-header">Audit Trail</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Complete history of governance activities</div>', unsafe_allow_html=True)
    
    # Display audit log
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Activity Log</div>', unsafe_allow_html=True)
    
    for idx, row in audit_df.iterrows():
        # Determine action color
        action_color = '#00c853' if 'Complete' in row['status_change'] or 'Added' in row['status_change'] else '#ff6d00' if 'Updated' in row['status_change'] or 'Changed' in row['status_change'] else '#d50000'
        
        st.markdown(f"""
        <div class="audit-item">
            <div class="audit-timestamp">{row['timestamp']}</div>
            <div class="audit-action">
                <span style="color: {action_color}; font-weight: 600;">{row['action']}</span>
                <span style="margin-left: 0.5rem; color: #455a64;">{row['control_name']}</span>
            </div>
            <div class="audit-detail">
                <span class="badge" style="background: #f8f9fa; color: #1a237e; border: 1px solid #e8eaf6;">
                    {row['status_change']}
                </span>
            </div>
            <div class="audit-user">by {row['user']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def show_report():
    """Display the Audit Report generation page"""
    data = st.session_state.data
    
    st.markdown('<div class="main-header">Audit Report</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Generate comprehensive governance audit report</div>', unsafe_allow_html=True)
    
    # Report preview
    with st.expander("Generate Governance Report", expanded=True):
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            <div class="section-card">
                <div class="section-title">Report Configuration</div>
                <p><strong>Report Type:</strong> AI Governance Assessment</p>
                <p><strong>System:</strong> Patient Intake Assistant</p>
                <p><strong>Generated:</strong> {}</p>
            </div>
            """.format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")), unsafe_allow_html=True)
        
        with col2:
            if st.button("Generate Report", type="primary", use_container_width=True):
                st.session_state.report_generated = True
    
    if st.session_state.get('report_generated', False):
        report = get_governance_report(data)
        
        st.markdown("---")
        st.markdown(f"""
        <div class="report-container">
            <h2 style="color: #1a237e; border-bottom: 3px solid #1a237e; padding-bottom: 0.5rem;">AI Governance Report</h2>
            <h3 style="color: #0d47a1; margin-top: 0.5rem;">{report['system_name']}</h3>
            
            <div class="report-grid">
                <div>
                    <p><span class="report-text">Business Owner:</span> <span class="report-value">{report['business_owner']}</span></p>
                    <p><span class="report-text">Use Case:</span> <span class="report-value">{report['use_case']}</span></p>
                    <p><span class="report-text">Model Provider:</span> <span class="report-value">{report['model_provider']}</span></p>
                </div>
                <div>
                    <p><span class="report-text">Risk Level:</span> <span style="color: #d50000; font-weight: 700;">{report['risk_level']}</span></p>
                    <p><span class="report-text">Governance Score:</span> <span style="color: #00c853; font-weight: 700;">{report['governance_score']}%</span></p>
                    <p><span class="report-text">Generated:</span> <span class="report-value">{report['generated_date']}</span></p>
                </div>
            </div>
            
            <h4 style="color: #1a237e; border-bottom: 2px solid #e8eaf6; padding-bottom: 0.5rem;">Controls Summary</h4>
            <div class="report-summary-grid">
                <div class="report-summary-item report-summary-total">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #1a237e;">{report['total_controls']}</div>
                    <div style="color: #455a64;">Total</div>
                </div>
                <div class="report-summary-item report-summary-complete">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #00c853;">{report['complete_controls']}</div>
                    <div style="color: #455a64;">Complete</div>
                </div>
                <div class="report-summary-item report-summary-partial">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #ff6d00;">{report['partial_controls']}</div>
                    <div style="color: #455a64;">Partial</div>
                </div>
                <div class="report-summary-item report-summary-missing">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #d50000;">{report['missing_controls']}</div>
                    <div style="color: #455a64;">Missing</div>
                </div>
            </div>
            
            <h4 style="color: #1a237e; border-bottom: 2px solid #e8eaf6; padding-bottom: 0.5rem; margin-top: 1.5rem;">Priority Actions</h4>
        """, unsafe_allow_html=True)
        
        for action in report['priority_actions']:
            priority_color = '#d50000' if action['risk_priority'] == 'High' else '#ff6d00' if action['risk_priority'] == 'Medium' else '#00c853'
            st.markdown(f"""
            <div class="report-action-item" style="border-left-color: {priority_color};">
                <strong style="color: #1a237e;">{action['control_name']}</strong>
                <span style="margin-left: 1rem; color: {priority_color}; font-weight: 600;">{action['risk_priority']} Priority</span>
                <span style="margin-left: 1rem; color: #455a64;">Status: {action['status']}</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
            <h4 style="color: #1a237e; border-bottom: 2px solid #e8eaf6; padding-bottom: 0.5rem; margin-top: 1.5rem;">Recommendations</h4>
            <div class="report-recommendations">
                <ol style="margin: 0; padding-left: 1.5rem; color: #1a237e; font-weight: 500;">
                    <li style="margin-bottom: 0.5rem;">Address all high-priority gaps immediately</li>
                    <li style="margin-bottom: 0.5rem;">Complete missing control documentation</li>
                    <li style="margin-bottom: 0.5rem;">Implement continuous monitoring framework</li>
                    <li>Establish regular governance review process</li>
                </ol>
            </div>
            <p style="margin-top: 1.5rem; text-align: center; color: #455a64; font-style: italic;">
                This report is generated for demonstration purposes. Aegis AI Governance - Audit Ready
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Download button
        report_text = f"""
AEGIS AI GOVERNANCE REPORT

System: {report['system_name']}
Business Owner: {report['business_owner']}
Risk Level: {report['risk_level']}
Governance Score: {report['governance_score']}%
Generated: {report['generated_date']}

CONTROLS SUMMARY
Total Controls: {report['total_controls']}
Complete: {report['complete_controls']}
Partial: {report['partial_controls']}
Missing: {report['missing_controls']}

PRIORITY ACTIONS
"""
        for action in report['priority_actions']:
            report_text += f"- {action['control_name']}: {action['risk_priority']} Priority - {action['status']}\n"
        
        st.download_button(
            label="Download Report",
            data=report_text,
            file_name=f"governance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )

def main():
    """Main application entry point"""
    
    # Sidebar navigation with enhanced styling
    st.sidebar.markdown("""
    <div class="sidebar-title">
        <h1>AEGIS</h1>
        <p>AI Governance</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    # Navigation buttons with custom styling
    pages = {
        "Overview": "Overview",
        "AI System": "AI System",
        "Controls": "Controls", 
        "Evidence": "Evidence",
        "Gaps & Actions": "Gaps & Actions",
        "Audit Trail": "Audit Trail",
        "Report": "Report"
    }
    
    for page_name, page_key in pages.items():
        if st.sidebar.button(page_name, use_container_width=True, key=page_key):
            st.session_state.page = page_name
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    <div class="sidebar-version">
        <div class="sidebar-version-inner">
            <div>Version 1.0<br><span class="highlight">Audit Ready</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Page routing
    page = st.session_state.page
    
    if page == "Overview":
        show_overview()
    elif page == "AI System":
        show_ai_system()
    elif page == "Controls":
        show_controls()
    elif page == "Evidence":
        show_evidence()
    elif page == "Gaps & Actions":
        show_gaps()
    elif page == "Audit Trail":
        show_audit_trail()
    elif page == "Report":
        show_report()

if __name__ == "__main__":
    main()  