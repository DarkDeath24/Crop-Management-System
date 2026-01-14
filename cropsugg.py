# cropsugg_streamlit.py
import streamlit as st

def run(district, taluk, month):
    st.subheader("Crop Suggestions")
    # Replace with your actual logic for crop suggestions
    suggestions = {
        1: ["Wheat", "Barley"],
        2: ["Rice", "Maize"],
        3: ["Ragi", "Jowar"]
    }
    
    month_suggestions = suggestions.get(month, ["No suggestion available"])
    
    st.write(f"For {district}, {taluk} in month {month}, suggested crops are:")
    for crop in month_suggestions:
        st.write(f"- {crop}")

