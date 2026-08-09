import streamlit as st
import pandas as pd
import plotly.express as px
from utils import metric_card,section_divider


def cancellation_dashboard(df):
    st.markdown(
        """
        <h2 style="color:#F87171;">
            ❌ Cancellation Analysis
        </h2>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <p style="color:#94A3B8; margin-top:-10px;">
            Analyze cancellation patterns, customer behavior and booking risk
        </p>
        """,
        unsafe_allow_html=True
    )

    total_booking=len(df)
    cancelled=int(df["is_canceled"].sum())
    successful=total_booking-cancelled
    cancel_rate=(
        cancelled/total_booking*100
        if total_booking else 0
    )
    col1,col2,col3,col4=st.columns(4)

    with col1:
        metric_card("Bookings",f"{total_booking:,}","📊")
    with col2:
        metric_card("Cancelled",f"{cancelled:,}","❌")
    with col3:
        metric_card("Successful",f"{successful:,}","✅")
    with col4:
        metric_card("Cancel Rate",f"{cancel_rate:.2f}%","📉")


    hotel_cancel=(df.groupby("hotel")["is_canceled"].mean().mul(100).reset_index())
    hotel_cancel.columns=["Hotel","Cancellation Rate"]
    fig=px.bar(
        hotel_cancel,
        x="Hotel",
        y="Cancellation Rate",
        color="Cancellation Rate",
        text_auto=".1f",
        title="Hotel Wise Cancellation Rate"
    )
    st.plotly_chart(fig,use_container_width=True)
    market=(df.groupby("market_segment")["is_canceled"].mean().mul(100).reset_index())
    market.columns=["Market","Cancellation"]
    fig=px.bar(
        market,
        x="Market",
        y="Cancellation",
        color="Cancellation",
        text_auto=".1f",
        title="Market Segment Cancellation"
    )
    st.plotly_chart(fig,use_container_width=True)
    deposit=(df.groupby("deposit_type")["is_canceled"].mean().mul(100).reset_index())
    deposit.columns=["Deposit","Cancellation"]
    fig=px.pie(
        deposit,
        names="Deposit",
        values="Cancellation",
        hole=.55,
        title="Deposit Type Impact"
    )
    st.plotly_chart(fig,use_container_width=True)
    lead=(
    df.groupby(pd.cut(df["lead_time"], bins=10),observed=False)["is_canceled"].mean().mul(100).reset_index()
    )
    lead.columns=["Lead Time","Cancellation"]
    lead["Lead Time"]=lead["Lead Time"].apply(lambda x: str(x))
    fig=px.line(
        lead,
        x="Lead Time",
        y="Cancellation",
        markers=True,
        title="Lead Time vs Cancellation"
    )
    st.plotly_chart(fig,use_container_width=True)
    stay=(
    df.groupby(pd.cut(df["total_stay"], bins=8), observed=False)["is_canceled"].mean().mul(100).reset_index()
    )
    stay.columns=["Stay","Cancellation"]
    stay["Stay"]=stay["Stay"].apply(lambda x: str(x))
    fig = px.bar(
        stay,
        x="Stay",
        y="Cancellation",
        color="Cancellation",
        text_auto=".1f",
        title="Stay Duration vs Cancellation"
    )
    st.plotly_chart(fig,use_container_width=True)
    month_order=[
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
    ]
    monthly=(
        df.groupby(["arrival_date_month"], observed=False)["is_canceled"]
        .mean()
        .mul(100)
        .reset_index()
    )
    monthly["month_order"] = monthly["arrival_date_month"].apply(
        lambda x: month_order.index(x)
    )

    monthly = monthly.sort_values("month_order")
    fig = px.line(
        monthly,
        x="arrival_date_month",
        y="is_canceled",
        markers=True,
        title="Monthly Cancellation Trend"
    )
    monthly.drop(columns="month_order", inplace=True)
    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Cancellation (%)"
    )
    st.plotly_chart(fig,use_container_width=True)

    section_divider()
    highest = hotel_cancel.sort_values(
        "Cancellation Rate",
        ascending=False
    ).iloc[0]

    lowest = hotel_cancel.sort_values(
        "Cancellation Rate"
    ).iloc[0]

    st.markdown(
        f"""
        <div class="business-insights">
            <div class="business-title">
                📌 Business Insights
            </div>
            <div class="insight-item">
                <span class="insight-icon">🔴</span>
                <span>
                    <b>Highest Cancellation:</b>
                    {highest['Hotel']}
                    ({highest['Cancellation Rate']:.2f}%)
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">🟢</span>
                <span>
                    <b>Lowest Cancellation:</b>
                    {lowest['Hotel']}
                    ({lowest['Cancellation Rate']:.2f}%)
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">📊</span>
                <span>
                    <b>Overall Cancellation Rate:</b>
                    {cancel_rate:.2f}%
                </span>
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )