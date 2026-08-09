import streamlit as st
from data_loader import load_data


df=load_data()

def sidebar(df):
    # =====================================================
    # LOGO
    # =====================================================

    st.sidebar.markdown(
        """
        <div class="sidebar-brand-title">
            🏨 Hotel Dashboard
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.image(
        "assets/logo.png",
        width=150
    )

    st.sidebar.markdown(
        """
        <div class="sidebar-brand-subtitle">
            Business Intelligence
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.markdown("---")

    # =====================================================
    # NAVIGATION
    # =====================================================

    st.sidebar.markdown("### 🧭 Navigation")

    pages = {
        "🏠 Overview": "overview",
        "📊 Booking Analysis": "booking",
        "❌ Cancellation Analysis": "cancellation",
        "💰 Revenue Analysis": "revenue",
        "📈 Advanced Analytics": "advanced"
    }

    selected_page = st.sidebar.radio(
        "Select Page",
        list(pages.keys()),
        key="navigation"
    )

    page = pages[selected_page]

    st.sidebar.markdown("---")

    # =====================================================
    # Fixtures
    # =====================================================

    months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
    ]
    if "hotel" not in st.session_state:
        st.session_state.hotel = list(df["hotel"].unique())

    if "city" not in st.session_state:
        st.session_state.city = sorted(df["city"].dropna().unique())

    if "month" not in st.session_state:
        st.session_state.month = months

    if "customer" not in st.session_state:
        st.session_state.customer = list(df["customer_type"].unique())

    if "market" not in st.session_state:
        st.session_state.market = list(df["market_segment"].unique())

    if "deposit" not in st.session_state:
        st.session_state.deposit = list(df["deposit_type"].unique())

    if "lead" not in st.session_state:
        st.session_state.lead = (
            int(df["lead_time"].min()),
            int(df["lead_time"].max())
        )

    if "stay" not in st.session_state:
        st.session_state.stay = (
            int(df["total_stay"].min()),
            int(df["total_stay"].max())
        )

    # =====================================================
    # FILTERS
    # =====================================================

    st.sidebar.markdown("### 🔍 Filters")

    hotel=st.sidebar.multiselect(
        "🏨 Hotel",
        options=df["hotel"].unique(),
        default=df["hotel"].unique(),
        key="hotel"
    )
    city=st.sidebar.multiselect(
        "🌍 City",
        options=sorted(df["city"].dropna().unique()),
        default=sorted(df["city"].dropna().unique()),
        key="city"
    )
    month=st.sidebar.multiselect(
        "📅 Month",
        months,
        default=months,
        key="month"
    )
    customer=st.sidebar.multiselect(
        "👨 Customer Type",
        df["customer_type"].unique(),
        default=df["customer_type"].unique(),
        key="customer"
    )
    market=st.sidebar.multiselect(
        "💼 Market Segment",
        df["market_segment"].unique(),
        default=df["market_segment"].unique(),
        key="market"
    )
    deposit=st.sidebar.multiselect(
        "💳 Deposit Type",
        df["deposit_type"].unique(),
        default=df["deposit_type"].unique(),
        key="deposit"
    )
    lead=st.sidebar.slider(
        "📆 Lead Time",
        int(df["lead_time"].min()),
        int(df["lead_time"].max()),
        (
            int(df["lead_time"].min()),
            int(df["lead_time"].max())
        ),
        key="lead"
    )
    stay=st.sidebar.slider(
        "🛏 Total Stay",
        int(df["total_stay"].min()),
        int(df["total_stay"].max()),
        (
            int(df["total_stay"].min()),
            int(df["total_stay"].max())
        ),
        key="stay"
    )
    st.sidebar.markdown("---")
    # =====================================================
    # RESET
    # =====================================================

    if st.sidebar.button("🔄 Reset All Filters", type="primary", use_container_width=True):
        for key in [
            "hotel",
            "city",
            "month",
            "customer",
            "market",
            "deposit",
            "lead",
            "stay",
        ]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()    

    # =====================================================
    # RETURN
    # =====================================================

    return {
        "page": page,
        "hotel": hotel,
        "city": city,
        "month": month,
        "customer": customer,
        "market": market,
        "deposit": deposit,
        "lead": lead,
        "stay": stay
    }