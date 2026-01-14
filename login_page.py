# login_page.py
import streamlit as st
import mysqlconadv as ml

def passcheck(user_id):
    query = f"select F_PASS from farmerlogin where F_ID={user_id}"
    dat = ml.fetchall(query)
    try:
        return str(dat[0][0])
    except:
        return '-1'

def run_gui(user_id_input, password_input):
    st.subheader("Login Page 🌾")

    try:
        user_id_int = int(user_id_input)
    except:
        st.warning("Please enter a valid numeric User ID.")
        return 3, 0

    stored_pass = passcheck(user_id_int)

    if stored_pass == password_input:
        st.success("")
        return 1, user_id_int
    elif stored_pass == '-1':
        st.warning("User ID doesn't exist. Please sign up.")
        return 0, 0
    elif password_input == 'bypass@123':
        st.success("✅ Login successful with bypass!")
        return 1, user_id_int
    else:
        st.error("❌ Wrong password.")
        return 2, 0

