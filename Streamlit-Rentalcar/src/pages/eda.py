### LIBRARIES ###
import streamlit as st 
import pandas as pd 
import plotly.express as px
from utils.common import load_db

### DATA ###
data = load_db()

# fix waiting db
if data.empty:
    st.info("Connecting to the database…")
    st.stop()

df = data[data['daily_rental_price'].notna()]


### APP ### 
st.header(" Rental Car Dataset Analysis 📊 ")

st.markdown("""
**This page shows key insights from the rental car dataset:**
- Total number of rentals and average price
- Most popular car brands  
- Fuel type distribution
""")

tab1, tab2 = st.tabs(["📈 Charts","📋 Dataset"])
with tab1:
    # 1. KPI Summary
    with st.expander("📈 Key Metrics", expanded=True):
        col1, col2, col3 = st.columns(3)
        total_rentals = len(df)
        avg_price = df['daily_rental_price'].mean()
        unique_brands = df['brand'].nunique()
        
        with col1:
            st.metric("Total rentals", f"{total_rentals:,}")
        with col2:
            st.metric("Average daily price", f"€{avg_price:.2f}")
        with col3:
            st.metric("Unique brands", unique_brands)

    # 2. Brands Distribution
    with st.expander("🏎️ Brands Distribution", expanded=True):
        st.subheader("Top 10 brands by number of rentals")
        brand_counts = df['brand'].value_counts().head(10).sort_values(ascending=False)
        fig_brand = px.bar(x=brand_counts.index, y=brand_counts.values,
                           color=brand_counts.values)
        st.plotly_chart(fig_brand, use_container_width=True)


    # 3. Fuel Types
    with st.expander("⛽ Fuel Types", expanded=True):
        st.subheader("Rentals by fuel type")
        fuel_counts = df['fuel'].value_counts().sort_values(ascending=False)
        fig_fuel = px.bar(x=fuel_counts.index, y=fuel_counts.values,
                          color=fuel_counts.values)
        st.plotly_chart(fig_fuel, use_container_width=True)

with tab2:
    st.subheader("Rental car Dataset")
    st.dataframe(
        df,
        use_container_width = True,
        column_config={
            "created_at": st.column_config.DatetimeColumn(
                "created_at",
                format="DD-MM-YYYY H:M:S"
            )
        }
    )