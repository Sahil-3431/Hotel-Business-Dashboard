import streamlit as st
import pandas as pd
import plotly.express as px
from utils import metric_card,section_divider

def revenue_dashboard(df):
    st.markdown(
        """
        <h2 style="color:#34D399;">
            💰 Revenue Analysis
        </h2>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <p style="color:#94A3B8; margin-top:-10px;">
            Analyze revenue performance, pricing trends and hotel profitability
        </p>
        """,
        unsafe_allow_html=True
    )
    df=df.copy()
    if "Revenue" not in df.columns:
        df["Revenue"]=df["adr"]*df["total_stay"]

    total_revenue=df["Revenue"].sum()
    avg_revenue=df["Revenue"].mean()
    max_revenue=df["Revenue"].max()
    avg_adr=df["adr"].mean()
    col1,col2,col3,col4=st.columns(4)
    with col1:
        metric_card(
            "Total Revenue",
            f"${total_revenue:,.0f}",
            "💰"
        )
    with col2:
        metric_card(
        "Avg Revenue",
        f"${avg_revenue:.2f}",
        "📈"
    )
    with col3:
        metric_card(
        "Max Revenue",
        f"${max_revenue:.2f}",
        "🏆"
    )
    with col4:
        metric_card(
        "Avg ADR",
        f"${avg_adr:.2f}",
        "💲"
    )
    hotel=(df.groupby("hotel", as_index=False)["Revenue"].sum())
    fig = px.bar(
        hotel,
        x="hotel",
        y="Revenue",
        color="hotel",
        text_auto=".2s",
        title="Revenue by Hotel"
    )
    st.plotly_chart(fig, use_container_width=True)
    month_order=[
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
    ]
    monthly=(df.groupby("arrival_date_month", as_index=False)["Revenue"].sum())
    monthly["arrival_date_month"] = pd.Categorical(
        monthly["arrival_date_month"],
        categories=month_order,
        ordered=True
    )
    monthly = monthly.sort_values("arrival_date_month")
    fig = px.line(
        monthly,
        x="arrival_date_month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend"
    )
    st.plotly_chart(fig, use_container_width=True)

    market=(df.groupby("market_segment", as_index=False)["Revenue"].sum())
    fig = px.treemap(
        market,
        path=["market_segment"],
        values="Revenue",
        title="Revenue by Market Segment"
    )
    st.plotly_chart(fig, use_container_width=True)

    customer=(df.groupby("customer_type", as_index=False)["Revenue"].sum())
    fig = px.pie(
        customer,
        names="customer_type",
        values="Revenue",
        hole=0.55,
        title="Revenue by Customer Type"
    )
    st.plotly_chart(fig, use_container_width=True)

    fig=px.histogram(
        df,
        x="adr",
        nbins=40,
        title="ADR Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    city=(
        df.groupby("city", as_index=False)["Revenue"].sum().sort_values("Revenue",ascending=False).head(10)
          )
    fig = px.bar(
        city,
        x="Revenue",
        y="city",
        orientation="h",
        color="Revenue",
        title="Top 10 Revenue Cities"
    )
    st.plotly_chart(fig, use_container_width=True)

    section_divider()
    st.markdown(
        """
        <div class="forecast-card">
            <div class="forecast-title">
                <div class="forecast-icon">📈</div>
                Revenue Forecast
            </div>
            <div class="forecast-message">
                Future revenue forecasting will be implemented using
                <b>Prophet Time-Series Forecasting</b>.
                The model will analyse historical revenue patterns,
                seasonality and trends to estimate future hotel revenue.
            </div>
            <div class="forecast-badge">
                🚀 Forecasting Module Coming Soon
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    hotel = df.groupby("hotel").agg(
        Bookings=("hotel", "count"),
        Revenue=("Revenue", "sum"),
        ADR=("adr", "mean")
    ).reset_index()
    
    st.dataframe(hotel,use_container_width=True)

    hotel_revenue = (
    df.groupby("hotel", observed=False)["adr"]
    .mean()
    .reset_index()
    )
    hotel_revenue.columns = ["Hotel", "Average ADR"]
    top_hotel = hotel_revenue.loc[
        hotel_revenue["Average ADR"].idxmax(),
        "Hotel"
    ]
    top_adr = hotel_revenue["Average ADR"].max()


    section_divider()

    st.markdown(
        f"""
        <div class="business-insights">
            <div class="business-title">
                💡 Revenue Insights
            </div>
            <div class="insight-item">
                <span class="insight-icon">💰</span>
                <span>
                    <b>Average ADR:</b>
                    ${df["adr"].mean():.2f}
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">🏨</span>
                <span>
                    <b>Best Performing Hotel:</b>
                    {top_hotel}
                    (${top_adr:.2f} Average ADR)
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">📊</span>
                <span>
                    <b>Revenue Performance:</b>
                    {top_hotel} is generating the highest average room rate
                    among the selected hotels.
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">🎯</span>
                <span>
                    <b>Business Opportunity:</b>
                    Premium pricing strategies can be explored during
                    high-demand periods.
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
