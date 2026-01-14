# schemes_streamlit.py
import streamlit as st
import webbrowser

def run():
    st.subheader("Government Schemes for Agriculture")
    choice = st.radio("Select Government", ["Karnataka", "India"])
    
    if st.button("Open Schemes Page"):
        if choice == "Karnataka":
            webbrowser.open_new("https://raitamitra.karnataka.gov.in/english")
        else:
            webbrowser.open_new("https://pmfby.gov.in/")

