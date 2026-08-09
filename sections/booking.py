import streamlit as st
import pandas as pd
import plotly.express as px
from utils import metric_card,section_divider

def booking_dashboard(df):
    section_divider()
    st.markdown(
        """
        <h2 style="color:#60A5FA;">
            📊 Booking Analysis
        </h2>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="color:#94A3B8; margin-top:-10px;">
            Detailed analysis of hotel booking behaviour
        </p>
        """,
        unsafe_allow_html=True
    )

    # =====================================================
    # KPI CALCULATIONS
    # =====================================================

    total_bookings = len(df)
    city_bookings = int((df["hotel"] == "City Hotel").sum())
    resort_bookings = int((df["hotel"] == "Resort Hotel").sum())
    avg_lead_time = df["lead_time"].mean()
    avg_stay = df["total_stay"].mean()

    # =====================================================
    # KPI CARDS
    # =====================================================

    col1,col2,col3,col4,col5 = st.columns(5)

    with col1:
        metric_card(
            "Total Bookings",
            f"{total_bookings:,}",
            "📊"
        )
    with col2:
        metric_card(
            "City Hotel",
            f"{city_bookings:,}",
            "🏙️"
        )
    with col3:
        metric_card(
            "Resort Hotel",
            f"{resort_bookings:,}",
            "🏖️"
        )
    with col4:
        metric_card(
            "Avg Lead Time",
            f"{avg_lead_time:.1f} Days",
            "📅"
        )
    with col5:
        metric_card(
            "Avg Stay",
            f"{avg_stay:.1f} Days",
            "🛏️"
        )
    st.markdown("<br>", unsafe_allow_html=True)
    section_divider()
    
    hotel=df["hotel"].value_counts().reset_index()
    hotel.columns=["Hotel","Bookings"]
    left,right=st.columns((1,2))
    with left:
        fig=px.pie(
            hotel,
            names="Hotel",
            values="Bookings",
            hole=.65,
            color="Hotel",
            title="Hotel Distribution"
        )
        fig.update_traces(textposition="inside",textinfo="percent+label")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.subheader("Hotel Booking Summary")
        hotel["Percentage"]=round(
            hotel["Bookings"]
            /
            hotel["Bookings"].sum()
            *100,
            2
        )
        st.dataframe(hotel,use_container_width=True,hide_index=True)
    month_order=[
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
    monthly=(
        df.groupby(["arrival_date_month","hotel"],observed=False).size().reset_index(name="Bookings")
    )
    monthly["arrival_date_month"]=pd.Categorical(monthly["arrival_date_month"],categories=month_order,ordered=True)
    monthly=monthly.sort_values("arrival_date_month")
    fig=px.line(
        monthly,
        x="arrival_date_month",
        y="Bookings",
        color="hotel",
        markers=True,
        title="Monthly Booking Trend"
        )
    fig.update_layout(
        height=500,
        legend_title="Hotel"
        )
    st.plotly_chart(fig,use_container_width=True)
    fig=px.bar(
        monthly,
        x="arrival_date_month",
        y="Bookings",
        color="hotel",
        barmode="group",
        title="Monthly Hotel Comparison"
        )
    fig.update_layout(height=500)
    st.plotly_chart(fig,use_container_width=True)
    city=(
        df["city"]
        .value_counts()
        .head(10)
        .rename_axis("City")
        .reset_index(name="Bookings")
        )
    fig=px.bar(
        city,
        x="Bookings",
        y="City",
        orientation="h",
        text="Bookings",
        color="Bookings",
        title="Top 10 Cities"
        )
    fig.update_layout(
        height=500,
        yaxis=dict(
        categoryorder="total ascending"
        )
        )
    st.plotly_chart(fig,use_container_width=True)
    market=(
        df["market_segment"]
        .value_counts()
        .reset_index()
        )
    market.columns=["Market","Bookings"]
    fig=px.treemap(
        market,
        path=["Market"],
        values="Bookings",
        title="Market Segment"
        )
    st.plotly_chart(fig,use_container_width=True)
    customer=(
        df["customer_type"]
        .value_counts()
        .reset_index()
        )
    customer.columns=["Customer","Bookings"]
    fig=px.pie(
        customer,
        names="Customer",
        values="Bookings",
        hole=.6,
        title="Customer Type"
        )
    st.plotly_chart(fig,use_container_width=True)
    meal=(
        df["meal"]
        .value_counts()
        .reset_index()
        )
    meal.columns=["Meal","Bookings"]
    fig=px.bar(
        meal,
        x="Meal",
        y="Bookings",
        color="Meal",
        text="Bookings",
        title="Meal Preference"
        )
    st.plotly_chart(fig,use_container_width=True)
    status=(
        df["reservation_status"]
        .value_counts()
        .reset_index()
        )
    status.columns=["Status","Bookings"]
    fig=px.pie(
        status,
        names="Status",
        values="Bookings",
        hole=.5,
        title="Reservation Status"
        )
    st.plotly_chart(fig,use_container_width=True)
    st.download_button(
        label="📥 Download Filtered Dataset",
        data=df.to_csv(index=False),
        file_name="Filtered_Hotel_Data.csv",
        mime="text/csv"
    )
    

