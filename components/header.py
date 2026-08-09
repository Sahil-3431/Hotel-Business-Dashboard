import streamlit as st


def show_header():
    st.markdown(
        """
        <div class="dashboard-header">
            <div class="header-content">
                <div class="header-icon">
                    🏨
                </div>
                <div class="header-text">
                    <div class="header-title">
                        Hotel Business Dashboard
                    </div>
                    <div class="header-subtitle">
                        Interactive Business Intelligence Dashboard
                    </div>
                </div>
            </div>
            <div class="header-decoration decoration-one"></div>
            <div class="header-decoration decoration-two"></div>
            <div class="header-decoration decoration-three"></div>
        </div>
        """,
        unsafe_allow_html=True
    )