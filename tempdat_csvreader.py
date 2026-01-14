# tempdat_streamlit.py
import streamlit as st
import csv

def run(district_name):
    path = f"/home/manya/Documents/Manya_Project_XII/Content/Data/Temp_Data/{district_name.upper().replace(' ','_')}.csv"
    
    try:
        with open(path, 'r') as f:
            reader = csv.reader(f)
            temps = []
            for i in reader:
                if i and i[0] != 'Jan':
                    temps = [int(round(float(j), 0)) for j in i]
                    break
            if temps:
                st.subheader(f"Monthly temperatures for {district_name}")
                st.line_chart(temps)
            else:
                st.error("No temperature data found")
    except FileNotFoundError:
        st.error("Invalid district or missing file")

