import streamlit as st
import pandas as pd


@st.cache_data(show_spinner=True)
def load_data():
    df = pd.read_csv("data/hotel_bookings_cleaned.csv")
    if "total_stay" not in df.columns:
        df["total_stay"] = (
            df["stays_in_weekend_nights"] +
            df["stays_in_week_nights"]
        )
    if "total_guests" not in df.columns:
        df["total_guests"] = (
            df["adults"] +
            df["children"].fillna(0) +
            df["babies"]
        )
    return df