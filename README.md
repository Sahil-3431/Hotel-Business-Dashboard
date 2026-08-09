# 🏨 Hotel Business Dashboard

An interactive Hotel Business Intelligence Dashboard built using Python, Pandas, Plotly and Streamlit.

The dashboard provides comprehensive insights into hotel bookings, cancellations, revenue performance, customer behaviour and advanced analytics.

---

## 🌐 Live Dashboard

🚀 Live App:

https://hotel-business-dashboard.streamlit.app/

---

## 📊 Project Overview

The Hotel Business Dashboard is designed to analyze hotel booking data and provide meaningful business insights through interactive visualizations and KPIs.

The dashboard allows users to dynamically filter the data and explore different aspects of hotel business performance.

---

## ✨ Key Features

### 🏠 Overview

- Total Bookings
- Cancelled Bookings
- Cancellation Rate
- Average ADR
- Total Guests
- Dataset Statistics
- Dataset Information
- Missing Value Analysis
- Excel Download

### 📊 Booking Analysis

- Hotel-wise Booking Analysis
- Monthly Booking Trends
- Top Cities
- Customer Type Analysis
- Market Segment Analysis
- Booking Distribution

### ❌ Cancellation Analysis

- Overall Cancellation Rate
- Hotel-wise Cancellation Rate
- Market Segment Cancellation
- Deposit Type Impact
- Lead Time vs Cancellation
- Stay Duration vs Cancellation
- Monthly Cancellation Trend
- Business Insights

### 💰 Revenue Analysis

- Revenue KPIs
- ADR Analysis
- Hotel-wise Revenue Performance
- Revenue Trends
- Market Segment Revenue Analysis
- Revenue Insights
- Revenue Forecast Section

### 📈 Advanced Analytics

- Customer Behaviour Analysis
- Booking Behaviour
- Lead Time Analysis
- Stay Duration Analysis
- Advanced Business Insights
- Interactive Analytics

---

## 🎛️ Interactive Filters

The dashboard provides customizable sidebar filters including:

- 🏨 Hotel
- 🌍 City
- 📅 Arrival Month
- 👨 Customer Type
- 💼 Market Segment
- 💳 Deposit Type
- 📆 Lead Time
- 🛏️ Total Stay

Users can reset all filters using the Reset Filters button.

---

## 🎨 Dashboard UI

The dashboard includes:

- Custom Header
- Custom Sidebar
- Purple & Blue Gradient Theme
- KPI Cards
- Light/Dark Theme
- Custom Section Dividers
- Interactive Plotly Charts
- Responsive Layout
- Professional Business Insights
- Dataset Information Cards

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming |
| Pandas | Data Analysis |
| NumPy | Numerical Computing |
| Plotly | Interactive Visualization |
| Streamlit | Dashboard & Web App |
| OpenPyXL | Excel Export |
| CSS | UI Customization |

---

## 📁 Project Structure

```text
Hotel_Business_Project/
│
├── app.py
├── config.py
├── data_loader.py
├── utils.py
├── style.css
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── hotel_data.csv
│
├── assets/
│   └── logo.png
│
├── components/
│   ├── __init__.py
│   ├── header.py
│   └── sidebar.py
│
└── sections/
    ├── __init__.py
    ├── booking.py
    ├── cancellation.py
    ├── revenue.py
    └── advanced.py