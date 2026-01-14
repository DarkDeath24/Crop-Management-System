# crop_management_streamlit.py
import streamlit as st
import time
import mysqlconadv as ml

# Import your renamed support files
import login_page as login
import signup_paget2 as signup
import guidelines as guidelines
import main_menu as main_menu  # Main menu
# other support files like plot_streamlit, etc., are imported inside main_menu if needed

# Streamlit page setup
st.set_page_config(page_title="Crop Management System 🌾", layout="wide")
st.title("🌾 Crop Management System")

# Connect to DB
ml.connect()

# Initialize session state variables if not present
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.user_name = None
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar navigation
menu = ["Sign In", "Create Account", "Forgot Password", "Guidelines", "About", "Exit"]
choice = st.sidebar.selectbox("Navigation", menu)

# ----- HOME -----
if choice == "Home":
    st.subheader("Welcome 🌾")
    if st.session_state.logged_in:
        st.success(f"Hello {st.session_state.user_name}, you are logged in.")
        main_menu.run(st.session_state.user_id, st.session_state.user_name)
    else:
        st.info("Welcome, 🌾\nPlease log in to access the main menu features.")

# ----- SIGN IN -----
elif choice == "Sign In":
    st.subheader("Login 🗝️")
    user_id_input = st.text_input("Enter User ID")
    password_input = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        login_result, user_id = login.run_gui(user_id_input, password_input)
        if login_result == 1:
            fname = ml.fetchone(f"SELECT F_Name FROM farmerlogin WHERE F_ID={user_id}")[0]
            st.session_state.logged_in = True
            st.session_state.user_id = user_id
            st.session_state.user_name = fname
            st.success(f"✅ Login successful! Welcome {fname}")
            st.success('')
            st.session_state.page = "Home"  # Redirect to Home/Main Menu
        elif login_result == 2:
            st.error("❌ Wrong password.")
        elif login_result == 0:
            st.warning("User ID doesn't exist. Please sign up.")

# ----- CREATE ACCOUNT -----
elif choice == "Create Account":
    st.subheader("Create New Account 📝")
    result = signup.run()
    if result == 1:
        st.success("Now please sign in using the sidebar to continue.")
    elif result == 0:
        st.error("Account creation failed or input invalid.")

# ----- FORGOT PASSWORD -----
elif choice == "Forgot Password":
    st.subheader("Forgot Password 🔑")
    f_id = st.text_input("Enter your Farmer ID", value="")
    game = st.text_input("1. Your favorite game").capitalize()
    city = st.text_input("2. Your birth city/town").capitalize()
    color = st.text_input("3. Your favourite color").capitalize()

    if st.button("Retrieve Password"):
        if f_id.isnumeric():
            f_id_int = int(f_id)
            data = ml.fetchall(f"SELECT * FROM farmerlogin WHERE F_ID={f_id_int}")
            if data:
                user_row = data[0]
                if user_row[5] == game and user_row[6] == city and user_row[7] == color:
                    st.success("✅ Security answers match!")
                    st.write(f"Username: {user_row[1]}")
                    st.write(f"Password: {user_row[2]}")
                    st.info("Go back to Sign In to login.")
                else:
                    st.error("Security answers do not match!")
            else:
                st.warning("Farmer ID not found")
        else:
            st.warning("Please enter a valid numeric Farmer ID")

# ----- GUIDELINES -----
elif choice == "Guidelines":
    st.subheader("Guidelines 📋")
    st.info('''1. The application provides an easy-to-use interface for managing crop-related data.

2. To begin, you must enter the required details such as crop name and region before submitting.

3. Use the navigation menu in the sidebar to move between different sections of the app.

4. Please create an account before signing in if you don't have an account.

5. Make sure to remember the ID given while creating the account. 

6. Ensure to remember your response to all the security questions asked during the creation of your account as that will be the only way to retrieve your password if lost.

7. Ensure to sign out before going to the other sections of the project using the sidebar.

8. To exit safely, use the exit option available at the sidebar
''')

# ----- ABOUT -----
elif choice == "About":
    st.subheader("About this software ℹ️")
    st.markdown("""
    This project was developed by MANYA J as a part of Class XII CBSE Investigatory Project.
    
    Crop Management System is a Python + MySQL program to help farmers manage crops efficiently.
    
    - Data about login credentials is stored in MySQL.
    - Rainfall & temperature data is stored in CSV files.
    - Seed orders are stored in binary files.
    """)
    time.sleep(2)

# ----- EXIT / LOGOUT -----
elif choice == "Exit":
    if st.session_state.logged_in:
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.user_name = None
        st.success("Signed out successfully! You are now a guest.")
        st.session_state.page = "Home"  # Redirect to Home
    else:
        st.info("👋 Bye! Have a nice day!")

# Show main menu automatically if logged in and on Home page
if st.session_state.logged_in and st.session_state.page == "Home":
    main_menu.run(st.session_state.user_id, st.session_state.user_name)

