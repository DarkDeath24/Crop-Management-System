import streamlit as st
import matplotlib.pyplot as plt

st.set_option('deprecation.showPyplotGlobalUse', False)

def run_gui(temperatures=[], months=None):
    """
    Display a bar graph of temperatures over months.
    """
    if not temperatures:
        st.warning("No temperature data provided!")
        return

    if months is None:
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    if len(temperatures) != len(months):
        st.warning("Number of temperatures and months must match!")
        return

    fig, ax = plt.subplots()
    ax.bar(months, temperatures, color='skyblue')
    ax.set_xlabel('Month')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title("Average Monthly Temperature 🌡️")

    # Annotate each bar
    for i, temp in enumerate(temperatures):
        ax.annotate(f"{temp}°C", xy=(i, temp + 0.5), ha='center')

    fig.tight_layout()
    st.pyplot(fig)

