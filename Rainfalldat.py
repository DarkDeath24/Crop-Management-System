# Rainfalldat_streamlit.py
import streamlit as st
import csv

def run(district_name, taluk_name):
    found = False
    path = "/home/manya/Documents/Manya_Project_XII/Content/Data/rainfalldat.csv"
    
    with open(path, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0].lower() == district_name.lower() and row[1].lower() == taluk_name.lower():
                st.subheader(f"Average seasonal rainfall data for {district_name}, {taluk_name}")
                st.write(f"- Average Cold weather rainfall: {row[2]} mm")
                st.write(f"- Average Hot weather rainfall: {row[3]} mm")
                st.write(f"- Average South-West monsoon rainfall: {row[4]} mm")
                st.write(f"- Average North-East monsoon rainfall: {row[5]} mm")
                found = True
                break
    
    if not found:
        st.error("Invalid district or taluk")

