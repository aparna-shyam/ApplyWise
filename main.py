import streamlit as st
import os
from dotenv import load_dotenv
from supabase import create_client

# 1. Load Secrets
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase = create_client(url, key)

st.set_page_config(page_title="HireHub Login", page_icon="🚀", layout="centered")

# --- AUTO-REDIRECT IF LOGGED IN ---
if 'user' in st.session_state:
    st.switch_page("pages/job_tracker.py")

# --- UI OVERHAUL CSS ---
st.markdown("""
    <style>
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .block-container { padding-top: 2rem; }
    .stApp { background: radial-gradient(circle at top left, #1e1e2f, #11111d); }
    [data-testid="stForm"] {
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        background-color: rgba(255, 255, 255, 0.02);
        padding: 2rem;
    }
    h1, h2, h3, p, label { color: white !important; }
    </style>
    """, unsafe_allow_html=True)

# --- UI CONTENT ---
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.title("🚀 HireHub")
    st.write("Stop searching. Start tracking. **Get hired.**")

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Sign In")
            
            if submit:
                try:
                    res = supabase.auth.sign_in_with_password({"email": email, "password": password})
                    # 1. Save user to session
                    st.session_state['user'] = res.user
                    st.success("Success! Redirecting...")
                    # 2. Redirect to the new page
                    st.switch_page("pages/job_tracker.py")
                except Exception:
                    st.error("Invalid credentials.")

    with tab2:
        with st.form("signup_form"):
            new_email = st.text_input("New Email")
            new_password = st.text_input("New Password (6+ chars)", type="password")
            signup_submit = st.form_submit_button("Create Account")
            
            if signup_submit:
                try:
                    res = supabase.auth.sign_up({"email": new_email, "password": new_password})
                    st.success("Verification email sent! Please check your inbox.")
                except Exception as e:
                    st.error(f"Error: {e}")