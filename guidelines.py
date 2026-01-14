# guidelines_streamlit.py
import streamlit as st

def run_gui():
    st.markdown("---")
    st.title("📋 Help")
    
    st.info("""
    **Important Guidelines**
    
    1. Use integer inputs for choices.
    2. Login with your account credentials.
    3. Create a new account if you don’t have one.
    4. Keep your login info safe.
    5. Enjoy the service! 🎉
    """)
    
    st.markdown("---")

