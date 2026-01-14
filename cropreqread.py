# cropreqread_streamlit.py
import streamlit as st
import os

def run_gui():
    st.subheader("Crops and Their Requirements 🌱")

    crop_dir = "/home/manya/Documents/Manya_Project_XII/Content/Data/Crop_req"

    if not os.path.exists(crop_dir) or not os.path.isdir(crop_dir):
        st.error("Crop requirements directory not found!")
        return

    # List all txt files in the folder
    crop_files = [f for f in os.listdir(crop_dir) if f.endswith(".txt")]
    if not crop_files:
        st.warning("No crop TXT files found in the directory.")
        return

    # Remove .txt for display in dropdown
    crop_names = [os.path.splitext(f)[0] for f in crop_files]
    selected_crop_name = st.selectbox("Select a crop to view its requirements:", crop_names)

    # Get actual filename corresponding to the selected crop
    selected_crop_file = crop_files[crop_names.index(selected_crop_name)]

    # Read and display the content
    path = os.path.join(crop_dir, selected_crop_file)
    try:
        with open(path, 'r') as f:
            content = f.read()
        st.markdown(f"### {selected_crop_name}")
        st.text(content)
    except Exception as e:
        st.error(f"Error reading the file: {e}")

