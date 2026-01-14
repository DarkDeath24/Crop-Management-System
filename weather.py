# weather_streamlit.py
import streamlit as st
import urllib.request
import webbrowser

def run():
    st.subheader("Weather Forecast")
    
    try:
        urllib.request.urlopen("https://www.google.co.in", timeout=3)
        st.info("Internet connected. Open IMD weather page.")
        if st.button("Open IMD Weather"):
            webbrowser.open_new("https://mausam.imd.gov.in/")
    except:
        st.error("No Internet! Please connect and try again.")

