import streamlit as st

def metric_card(title, value, icon="📊"):
    st.markdown(
        f"""
        <div class="custom-metric-card">
            <div class="metric-top">
                <div class="metric-icon">
                    {icon}
                </div>
                <div class="metric-title">
                    {title}
                </div>
            </div>
            <div class="metric-value">
                {value}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def section_divider():
    st.markdown(
        """
        <div class="section-divider"></div>
        """,
        unsafe_allow_html=True
    )