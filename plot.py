# crop_prices_streamlit.py
import streamlit as st
import matplotlib.pyplot as plt

def run():
    st.subheader("Minimum Support Prices (MSP) of Crops 📈")

    # Dictionary of crops with their MSP values per year
    crop_data = {
        "Rice":      [961,978,1020,1045,1117,1166,1208,1868,1962,2066,2529,2809,3004],
        "Jowar":     [1269,1370,1467,1501,1556,1619,1698,2640,2738,2990,3225,3421,3749],
        "Ragi":      [1338,1474,1688,1733,1861,1931,2100,3295,3377,3578,3846,4290,4886],
        "Bajra":     [768,832,893,925,949,990,1083,2150,2250,2350,2500,2625,2775],
        "Wheat":     [687,679,744,785,797,817,866,1975,2015,2125,2125,2275,2425],
        "Groundnut": [2720,3232,3314,3371,3159,3260,3394,5275,5550,5850,6377,6783,7263],
        "Sugarcane": [120,123,140,140,145,157,156,285,290,291,307,340,355],
        "Sunflower": [1260,1307,1504,1702,1871,2123,2212,5885,6015,6400,6760,7280,7721],
        "Mustard":   [1260,1307,1504,1702,1871,2123,2212,4650,5050,5450,5450,5650,6000],
        "Arhar(Tur)":[3090,3105,3237,3241,3318,3432,3636,6000,6300,6600,7000,7550,8000]
    }

    years = ['2013-14','2014-15','2015-16','2016-17','2017-18','2018-19','2019-20',
             '2020-21','2021-22','2022-23','2023-24','2024-25','2025-26(Expected)']

    # Dropdown to select crop
    crop = st.selectbox("Select a crop to view MSP trend:", list(crop_data.keys()))

    if crop:
        y = crop_data[crop]

        fig, ax = plt.subplots(figsize=(10,5))
        ax.plot(years, y, marker='o', markersize=5, color='green')
        ax.set_xlabel("Years")
        ax.set_ylabel("MSP (₹ per quintal)")
        ax.set_title(f"{crop} - MSP Over Years")

        # Annotate values
        for i, val in enumerate(y):
            ax.annotate(f"₹{val}", xy=(i, val+0.02*max(y)), ha='center')

        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig)

