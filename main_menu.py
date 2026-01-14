# Main_menu_streamlit.py
import streamlit as st
import district, Rainfalldat as rc, ANRainfalldat as arc
import tempdat_csvreader as tr, cropreqread, cropsugg, plot, schemes, weather, seedbin, status, guidelines as g

def run(user_id=None, user_name=None):
    # Initialize session state if not present
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.user_name = None

    if user_id and user_name:
        st.session_state.logged_in = True
        st.session_state.user_id = user_id
        st.session_state.user_name = user_name

    st.title(f"Welcome, {st.session_state.user_name if st.session_state.logged_in else 'Guest'} 🌾")

    # Check login for features requiring authentication
    if not st.session_state.logged_in:
        st.info("Please log in to access the main menu features.")
        st.stop()  # Stop further execution until logged in

    options = [
        "Average seasonal taluk-wise rainfall data",
        "Annual taluk-wise rainfall data",
        "Average monthly temperature data",
        "Crops and their requirements",
        "Get a crop suggestion based on available conditions",
        "Variation in market rates of various crops (previous years' trends)",
        "Schemes available from the government",
        "Weather forecast",
        "Place an order for seeds",
        "Update crop status",
        "Help",
        "Sign Out"
    ]

    choice = st.selectbox("Select an action", options)

    if choice == "Average seasonal taluk-wise rainfall data":
        st.subheader("Average seasonal taluk-wise rainfall data")
        a, b = district.run()
        rc.run(a, b)

    elif choice == "Annual taluk-wise rainfall data":
        st.subheader("Annual taluk-wise rainfall data")
        a, b = district.run()
        arc.run(a, b)

    elif choice == "Average monthly temperature data":
        st.subheader("Average monthly temperature data")
        a, b = district.run()
        tr.run(a)

    elif choice == "Crops and their requirements":
        st.subheader("Crops and their info")
        cropreqread.run_gui()

    elif choice == "Get a crop suggestion based on available conditions":
        st.subheader("Crop Suggestion")
        a, b = district.run()
        month = st.number_input("Select month to sow seeds (1-12)", min_value=1, max_value=12, step=1)
        cropsugg.run(a, b, int(month))

    elif choice == "Variation in market rates of various crops (previous years' trends)":
        st.subheader("Variation in market rates")
        plot.run()

    elif choice == "Schemes available from the government":
        st.subheader("Government Schemes")
        schemes.run()

    elif choice == "Weather forecast":
        st.subheader("Weather Forecast")
        weather.run()

    elif choice == "Place an order for seeds":
        st.subheader("Place an order for seeds")
        seedbin.run(st.session_state.user_id)

    elif choice == "Update crop status":
        st.subheader("Update crop status")
        status.run(st.session_state.user_id)

    elif choice == "Help":
        g.run_gui()

    elif choice == "Sign Out":
    	st.session_state.logged_in = False
    	st.session_state.user_id = None
    	st.session_state.user_name = None
    	st.success("✅ Signed out successfully!")
    
    # Stop further execution so the user sees the login prompt next
    st.stop()


