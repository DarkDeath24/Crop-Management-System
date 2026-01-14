# seedbin_streamlit.py
import streamlit as st
import pickle

def run(user_id):
    path = "/home/manya/Documents/Manya_Project_XII/Content/Data/seed.bin"
    
    try:
        with open(path, 'rb') as f:
            seed = pickle.load(f)
    except FileNotFoundError:
        seed = []
    
    st.subheader("Place Seed Order")
    crops = ["Rice", "Jowar", "Ragi", "Bhajra", "Wheat", "Groundnut",
             "Sugarcane", "Sunflower", "Mustard", "Arhar(Tur)"]
    crop = st.selectbox("Select Crop", crops)
    qty = st.text_input("Enter quantity (kg)")
    
    if st.button("Place Order"):
        order = {user_id: f"{crop} {qty} kgs"}
        seed.append(order)
        with open(path, 'wb') as f:
            pickle.dump(seed, f)
        st.success(f"Order for {crop} ({qty} kgs) added successfully")

