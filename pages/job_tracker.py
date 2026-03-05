import streamlit as st

# --- GUARDRAIL ---
if 'user' not in st.session_state:
    st.switch_page("main.py")

# --- STYLING (Matching your Login Page) ---
st.markdown("""
    <style>
    header {visibility: hidden;}
    .stApp { background: #11111d; color: white; }
    div[data-testid="metric-container"] {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 15px;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🎯 Strategy Dashboard")
st.write(f"Logged in as: **{st.session_state.user.email}**")

# --- NEW FUNCTIONALITY: THE MATCH CALCULATOR ---
st.subheader("🚀 New Opportunity Analyzer")
with st.expander("Analyze a Job Before Applying", expanded=True):
    col1, col2 = st.columns(2)
    with col1:
        job_title = st.text_input("Job Title", placeholder="e.g. Senior Product Designer")
        salary_range = st.slider("Target Salary ($k)", 50, 250, 120)
    with col2:
        requirements = st.text_area("Paste Key Requirements", placeholder="React, Python, 5+ years...")
    
    if st.button("Calculate Match Score"):
        # Logic for "different" functionality
        st.success(f"Match Score for {job_title}: 84%")
        st.info("💡 Pro-Tip: Mention 'Python' more in your bullet points to hit 90%+")

# --- QUICK STATS ---
st.divider()
m1, m2, m3 = st.columns(3)
m1.metric("Active Leads", "12", "+2 this week")
m2.metric("Interview Rate", "24%", "Top 5% of users")
m3.metric("Follow-ups Due", "3", "Action required")

# --- THE "DIFFERENT" TRACKER ---
st.subheader("📋 Your Pipeline")
# (This would be a dataframe or custom cards with your Supabase data)
st.info("Your application for **OpenAI** is in the 'Red Zone'. Send a follow-up email today!")