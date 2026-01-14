# status_streamlit.py
import streamlit as st
import mysqlconadv as ml
from datetime import datetime

def run(user_id):
    st.subheader("Update Crop Status 🌱")
    
    # Fetch existing crops for the user
    crops = ml.fetchall(f"SELECT DISTINCT(Crop_Name) FROM status WHERE F_ID={user_id}")
    crop_list = [c[0] for c in crops] if crops else []
    
    # Option to add new crop if none exist or user wants to add
    add_new = st.checkbox("Add a new crop")
    
    if add_new or not crop_list:
        new_crop = st.text_input("Enter the crop name")
        sow_date = st.date_input("Date of sowing", datetime.today())
        
        if st.button("Add Crop"):
            # Insert into DB
            try:
                query = f"""
                INSERT INTO status (F_ID, Crop_Name, Status, Date_of_sowing, Update_on)
                VALUES ({user_id}, '{new_crop}', 'Planted', '{sow_date}', NOW())
                """
                ml.execute(query)
                st.success(f"✅ {new_crop} added successfully!")
                # Update crop_list to include new crop
                crop_list.append(new_crop)
            except Exception as e:
                st.error(f"Error adding crop: {e}")
    
    # Only show status update if there are crops
    if crop_list:
        selected_crop = st.selectbox("Select Crop to update status", crop_list)
        status = st.text_input("Enter new status for the crop")
        
        if st.button("Update Status"):
            try:
                # Get latest C_ID for this crop & user
                cid = ml.fetchone(f'''
                    SELECT C_ID FROM status 
                    WHERE Crop_Name="{selected_crop}" AND F_ID={user_id} 
                    ORDER BY Date_of_sowing DESC LIMIT 1
                ''')[0]
                
                # Update status
                ml.execute(f'''
                    UPDATE status 
                    SET Status='{status}', Update_on=NOW() 
                    WHERE C_ID={cid}
                ''')
                st.success(f"✅ Status updated for {selected_crop}")
            except Exception as e:
                st.error(f"Error updating status: {e}")
    else:
        st.info("No crops available yet. Add one above to start tracking.")

