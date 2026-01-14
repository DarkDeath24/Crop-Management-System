# ANRainfalldat_streamlit.py
import streamlit as st
import csv
import os

def run(district_name, taluk_name):
    # Path to CSV
    path = "/home/manya/Documents/Manya_Project_XII/Content/Data/rainfalldat.csv"
    
    if not os.path.exists(path):
        st.error(f"CSV file not found at: {path}")
        return

    try:
        with open(path, 'r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            headers = next(reader, None)  # First row as headers (optional)
            found = False
            for row in reader:
                if len(row) < 3:
                    continue
                if row[0].strip().lower() == district_name.strip().lower() and row[1].strip().lower() == taluk_name.strip().lower():
                    st.subheader(f"Annual rainfall data for {district_name}, {taluk_name}")
                    years = row[2:]
                    st.write('')
                    found = True
                    break
            if not found:
                st.error("Invalid district or taluk")
    except Exception as e:
        st.error(f"Error reading CSV: {e}")

