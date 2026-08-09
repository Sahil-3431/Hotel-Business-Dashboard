import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils import metric_card,section_divider

def advanced_dashboard(df):
    st.markdown(
        """
        <h2 style="color:#A78BFA;">
            📈 Advanced Analytics
        </h2>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <p style="color:#94A3B8; margin-top:-10px;">
            Explore customer behavior, booking patterns and advanced business insights
        </p>
        """,
        unsafe_allow_html=True
    )
    # =====================================================
    # ADVANCED ANALYTICS KPI
    # =====================================================

    total_bookings = len(df)
    # -----------------------------------------------------
    # 1. Repeat Guest Rate
    # -----------------------------------------------------

    if "is_repeated_guest" in df.columns and total_bookings > 0:
        repeat_guest_rate = (
            df["is_repeated_guest"].mean() * 100
        )

    else:
        repeat_guest_rate = 0

    # -----------------------------------------------------
    # 2. Top City
    # -----------------------------------------------------

    if "city" in df.columns and not df["city"].dropna().empty:
        top_city = (
            df["city"]
            .value_counts()
            .idxmax()
        )
        top_city_count = (
            df["city"]
            .value_counts()
            .max()
        )
    else:
        top_city = "N/A"
        top_city_count = 0

    # -----------------------------------------------------
    # 3. Non-Refundable Rate
    # -----------------------------------------------------

    if total_bookings > 0:
        non_refundable_rate = (
            df["deposit_type"]
            .eq("Non Refund")
            .mean() * 100
        )

    else:
        non_refundable_rate = 0


    # -----------------------------------------------------
    # 4. Average Guests per Booking
    # -----------------------------------------------------

    if total_bookings > 0:
        avg_guests = (
            df["total_guests"].mean()
        )

    else:
        avg_guests = 0


    # -----------------------------------------------------
    # 5. Average Total Stay
    # -----------------------------------------------------

    if total_bookings > 0:
        avg_total_stay = (
            df["total_stay"].mean()
        )
    else:
        avg_total_stay = 0


    # =====================================================
    # KPI CARDS
    # =====================================================

    col1,col2,col3,col4,col5 = st.columns(5)
    with col1:
        metric_card(
            "Repeat Guest Rate",
            f"{repeat_guest_rate:.2f}%",
            "🔁"
        )
    with col2:
        metric_card(
            "Top City",
            str(top_city),
            "🌍"
        )
    with col3:
        metric_card(
            "Non-Refundable Rate",
            f"{non_refundable_rate:.2f}%",
            "💳"
        )
    with col4:
        metric_card(
            "Avg Guests / Booking",
            f"{avg_guests:.2f}",
            "👥"
        )
    with col5:
        metric_card(
            "Avg Total Stay",
            f"{avg_total_stay:.2f} Days",
            "🛏️"
        )

    numeric=df.select_dtypes(include="number")
    corr=numeric.corr(numeric_only=True)
    fig = px.imshow(
        corr,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu_r",
        title="Correlation Heatmap"
    )
    st.plotly_chart(fig,use_container_width=True)

    fig=px.histogram(
        df,
        x="adr",
        nbins=40,
        marginal="box",
        title="ADR Distribution"
    )
    st.plotly_chart(fig,use_container_width=True)

    fig=px.histogram(
        df,
        x="lead_time",
        nbins=50,
        color="hotel",
        title="Lead Time Distribution"
    )
    st.plotly_chart(fig,use_container_width=True)

    fig=px.scatter(
        df.sample(min(5000, len(df))),
        x="lead_time",
        y="adr",
        color="hotel",
        opacity=0.7,
        title="ADR vs Lead Time"
    )
    st.plotly_chart(fig, use_container_width=True)

    guest=(df.groupby("hotel", as_index=False)["total_guests"].mean())
    fig=px.bar(
        guest,
        x="hotel",
        y="total_guests",
        color="hotel",
        text_auto=".2f",
        title="Average Guests per Booking"
    )
    st.plotly_chart(fig,use_container_width=True)

    stay=pd.DataFrame({
        "Type":["Weekend","Week"],
        "Nights":[
            df["stays_in_weekend_nights"].sum(),
            df["stays_in_weekdays_nights"].sum()
        ]
    })
    fig=px.pie(
        stay,
        names="Type",
        values="Nights",
        hole=.55,
        title="Weekend vs Weekday Nights"
    )
    st.plotly_chart(fig, use_container_width=True)

    country=(df["city"].value_counts().head(15).reset_index())
    country.columns=["Country","Bookings"]
    fig = px.bar(
        country,
        x="Bookings",
        y="Country",
        orientation="h",
        color="Bookings",
        title="Top Countries"
    )
    st.plotly_chart(fig,use_container_width=True)

    status=(df["reservation_status"].value_counts().reset_index())
    status.columns=["Status","Count"]
    fig=px.funnel(
        status,
        x="Count",
        y="Status",
        title="Reservation Status Funnel"
    )
    st.plotly_chart(fig,use_container_width=True)

    hotel=(df.groupby("hotel", as_index=False)["adr"].mean())
    fig=px.bar(
        hotel,
        x="hotel",
        y="adr",
        color="hotel",
        text_auto=".2f",
        title="Average ADR by Hotel"
    )
    st.plotly_chart(fig,use_container_width=True)

    month_order=[
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
    ]
    monthly=(df.groupby("arrival_date_month", as_index=False)["adr"].mean())
    monthly["month_no"]=monthly["arrival_date_month"].apply(
        lambda x: month_order.index(x)
    )
    monthly=monthly.sort_values("month_no")
    fig=px.line(
        monthly,
        x="arrival_date_month",
        y="adr",
        markers=True,
        title="Monthly Average ADR"
    )
    st.plotly_chart(fig,use_container_width=True)

    agent=(df["agent"].fillna(0).value_counts().head(10).reset_index())
    agent.columns=["Agent","Bookings"]
    fig=px.bar(
        agent,
        x="Agent",
        y="Bookings",
        color="Bookings",
        title="Top Booking Agents"
    )
    st.plotly_chart(fig, use_container_width=True)

    section_divider()
    st.markdown(
        """
        <div class="business-insights">
            <div class="business-title">
                🧠 Advanced Business Insights
            </div>
            <div class="insight-item">
                <span class="insight-icon">👥</span>
                <span>
                    Customer behaviour differs across booking segments.
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">📆</span>
                <span>
                    Booking patterns vary based on lead time and stay duration.
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">💼</span>
                <span>
                    Market segment analysis can help identify high-value customers.
                </span>
            </div>
            <div class="insight-item">
                <span class="insight-icon">🎯</span>
                <span>
                    These patterns can support better pricing and marketing decisions.
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


