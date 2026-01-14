# signup_paget2_streamlit.py
import streamlit as st
import mysqlconadv as ml
import random

# Ensure database is connected
ml.connect()

def uniqchk(a, c):
    if c == 'em':
        dat = ml.fetchall("SELECT E_mail FROM farmerlogin")
        return 0 if a in [i[0] for i in dat] else 1
    elif c == 'ph':
        if not a.isnumeric(): 
            return 2
        dat = ml.fetchall("SELECT Phone FROM farmerlogin")
        return 0 if a in [str(i[0]) for i in dat] else 1

def F_ID_Generator():
    dat = ml.fetchone("SELECT F_ID FROM farmerlogin ORDER BY F_ID DESC")
    return 1 if dat is None else int(dat[0]) + 1

def run():
    st.subheader("Sign Up 📝")
    
    # Generate Farmer ID
    ID = F_ID_Generator()
    st.info(f"Your Farmer ID: {ID} (Remember this!)")
    
    # Inputs
    name = st.text_input("Full Name").upper()
    passwd = st.text_input("Password", type="password")
    passwd2 = st.text_input("Retype Password", type="password")
    email = st.text_input("Email ID")
    phone = st.text_input("Phone Number")
    
    game = st.text_input("Security Q1: Your favorite game").capitalize()
    city = st.text_input("Security Q2: Your birth city/town").capitalize()
    color = st.text_input("Security Q3: Your favourite color").capitalize()
    
    # Initialize CAPTCHA in session_state
    if "captcha_number" not in st.session_state:
        st.session_state.captcha_number = random.randint(1000, 9999)
    
    captcha_input = st.text_input(f"CAPTCHA Verification: Enter the number {st.session_state.captcha_number}")
    
    if st.button("Sign Up"):
        # Password check
        if passwd != passwd2:
            st.error("Passwords do not match!")
            return 0
        
        # Email check
        if uniqchk(email, 'em') != 1:
            st.error("Email already in use.")
            return 0
        
        # Phone check
        phone_check = uniqchk(phone, 'ph')
        if phone_check != 1:
            if phone_check == 0:
                st.error("Phone number already in use.")
            else:
                st.error("Invalid phone number.")
            return 0
        
        # CAPTCHA check
        if not captcha_input:
            st.warning("Enter CAPTCHA to proceed.")
            return 0
        try:
            if int(captcha_input) != st.session_state.captcha_number:
                st.error("CAPTCHA verification failed!")
                st.session_state.captcha_number = random.randint(1000, 9999)  # regenerate
                return 0
        except ValueError:
            st.error("CAPTCHA must be numeric!")
            return 0
        
        # Insert into database
        query = f"""
            INSERT INTO farmerlogin
            VALUES ('{ID}', '{name}', '{passwd}', '{email}', '{phone}', '{game}', '{city}', '{color}')
        """
        ml.execute(query)
        st.success("✅ Account created successfully!")
        
        # Reset CAPTCHA for next signup
        st.session_state.captcha_number = random.randint(1000, 9999)
        return 1

