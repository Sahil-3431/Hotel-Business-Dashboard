import streamlit as st
import pandas as pd
from io import BytesIO
from io import StringIO
from html import escape

from config import *
from data_loader import load_data
from utils import metric_card, section_divider

from components.header import show_header
from components.sidebar import sidebar

from sections.booking import booking_dashboard
from sections.cancellation import cancellation_dashboard
from sections.revenue import revenue_dashboard
from sections.advanced import advanced_dashboard

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=LAYOUT,
    initial_sidebar_state=SIDEBAR
)

def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
load_css()
df = load_data()

show_header()
section_divider()

filters = sidebar(df)

selected_page = filters["page"]

hotel = filters["hotel"]
city = filters["city"]
month = filters["month"]
customer = filters["customer"]
market = filters["market"]
deposit = filters["deposit"]
lead = filters["lead"]
stay = filters["stay"]

filtered=df[
    (df["hotel"].isin(hotel)) &
    (df["city"].isin(city)) &
    (df["arrival_date_month"].isin(month)) &
    (df["customer_type"].isin(customer)) &
    (df["market_segment"].isin(market)) &
    (df["deposit_type"].isin(deposit)) &
    (df["lead_time"].between(lead[0], lead[1])) &
    (df["total_stay"].between(stay[0], stay[1]))
].copy()

if filtered.empty:
    st.warning("⚠️ No records found for the selected filters.")
    st.stop()

if selected_page == "overview":
    section_divider()
    st.title("🏠 Overview")
    st.markdown("Hotel Business Executive Overview")

    total_bookings = len(filtered)
    cancelled = int(filtered["is_canceled"].sum())
    cancel_rate = (
        cancelled / total_bookings * 100
        if total_bookings else 0
    )
    avg_adr = filtered["adr"].mean()
    total_guest = filtered["total_guests"].sum()
    avg_stay = filtered["total_stay"].mean()

    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
        metric_card(
            "Bookings",
            f"{total_bookings:,}",
            "📊"
        )
    with col2:
        metric_card(
            "Cancelled",
            f"{cancelled:,}",
            "❌"
        )
    with col3:
        metric_card(
            "Cancel %",
            f"{cancel_rate:.2f}%",
            "📉"
        )
    with col4:
        metric_card(
            "Average ADR",
            f"${avg_adr:.2f}",
            "💰"
        )
    with col5:
        metric_card(
            "Guests",
            f"{int(total_guest):,}",
            "👥"
        )

    section_divider()
    st.markdown(
    """
    <h3 style="color:#60A5FA;">
        📋 Dataset Preview
    </h3>
    """,
    unsafe_allow_html=True
    )
    st.dataframe(
        df.head(),
        use_container_width=True
    )
    # =========================================================
    # DASHBOARD STATISTICS
    # =========================================================

    with st.expander("📈 Dashboard Statistics"):
        st.markdown(
            """
            <div style="
                padding: 10px 0;
                font-size: 14px;
                color: var(--text-secondary);
            ">
                Statistical summary of the currently filtered dataset.
            </div>
            """,
            unsafe_allow_html=True
        )
        st.dataframe(filtered.describe().round(2),use_container_width=True)

    # =========================================================
    # DATASET INFORMATION
    # =========================================================

    from io import StringIO
    buffer = StringIO()
    filtered.info(buf=buffer)
    dataset_info = buffer.getvalue()
    with st.expander("📄 Dataset Information"):
        st.markdown(
            """
            <div class="dataset-info-heading">
                📄 Dataset Structure
            </div>
            <div class="dataset-info-description">
                Detailed information about columns, data types,
                non-null values and memory usage.
            </div>
            """,
            unsafe_allow_html=True
        )
        st.code(dataset_info,language="text")

    # =========================================================
    # MISSING VALUES
    # =========================================================

    missing = filtered.isnull().sum()
    missing = missing[missing > 0]
    with st.expander("⚠️ Missing Values"):
        if missing.empty:
            st.success("✅ No missing values found in the filtered dataset.")
        else:
            missing_df = (missing.reset_index())
            missing_df.columns = ["Column","Missing Values"]
            st.dataframe(missing_df,use_container_width=True,hide_index=True)
    # =========================================================
    # DOWNLOAD FILTERED DATA
    # =========================================================

    output = BytesIO()
    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:
        filtered.to_excel(writer,index=False,sheet_name="Hotel Data")
    st.download_button(
        label="📥 Download Filtered Excel",
        data=output.getvalue(),
        file_name="Hotel_Data.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

    section_divider()
    st.markdown(
        """
        <div class="executive-summary">
            <div class="executive-title">
                💡 Executive Summary
            </div>
            <div class="executive-item">
                <span class="executive-icon">💰</span>
                <span>Revenue is mainly generated by <b>City Hotel</b>.</span>
            </div>
            <div class="executive-item">
                <span class="executive-icon">🏖️</span>
                <span><b>Resort Hotel</b> has comparatively lower bookings.</span>
            </div>
            <div class="executive-item">
                <span class="executive-icon">📆</span>
                <span>Longer <b>Lead Time</b> is associated with higher cancellation.</span>
            </div>
            <div class="executive-item">
                <span class="executive-icon">💼</span>
                <span><b>Online TA</b> is the dominant market segment.</span>
            </div>
            <div class="executive-item">
                <span class="executive-icon">📈</span>
                <span><b>ADR</b> is higher during peak months.</span>
            </div>
            <div class="executive-item">
                <span class="executive-icon">✅</span>
                <span><b>Direct customers</b> show comparatively lower cancellation.</span>
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )
    section_divider()
    st.markdown(
        """
        <div class="developer-card">
            <div class="developer-icon">
                👨‍💻
            </div>
            <div class="developer-content">
                <div class="developer-label">
                    DEVELOPED BY
                </div>
                <div class="developer-name">
                    Sahil Khan
                </div>
                <div class="developer-role">
                    Data Analyst & Python Developer
                </div>
                <div class="developer-tech">
                    <span>🐍 Python</span>
                    <span>🗄️ SQL</span>
                    <span>📊 Power BI</span>
                    <span>🤖 Machine Learning</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    section_divider()
    st.markdown(
        """
        <div class="copyright-text">
            © 2026 <b>Hotel Business Dashboard</b>
            <br>
            <span>Built with Python & Streamlit</span>
        </div>
        """,
        unsafe_allow_html=True
    )

elif selected_page == "booking":
    booking_dashboard(filtered)

elif selected_page == "cancellation":
    cancellation_dashboard(filtered)

elif selected_page == "revenue":
    revenue_dashboard(filtered)

elif selected_page == "advanced":
    advanced_dashboard(filtered)
