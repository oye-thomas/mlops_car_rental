### LIBRARIES ###
import streamlit as st
import pandas as pd
from utils.common import load_db, write_on_db
import os
import requests

### DATA ###
df = load_db()

# fix waiting db
if df.empty:
    st.info("Connecting to the database…")
    st.stop()



FASTAPI_URL = os.environ['FASTAPI_URL']
df_prediction = df[df['daily_rental_price_predict'].notna()]

### APP ### 
st.header(" Daily Rental Car estimator 💵 ")

st.markdown("""
**Enter car details to get a daily rental price prediction.**
""")

# --- Form ---
with st.form(key="price_form"):
    # === 1. CAR IDENTITY ===
    col1, col2, col3 = st.columns(3)
    with col1: 
        brand = st.selectbox("Brand", sorted(df['brand'].unique()))
    with col2: 
        car_type = st.selectbox("Car type", sorted(df['car_type'].unique()))
    with col3: 
        paint_color = st.selectbox("Color", sorted(df['paint_color'].unique()))

    # === 2. ENGINE & PERFORMANCE ===
    col1, col2 = st.columns(2)
    with col1:
        fuel = st.selectbox("Fuel", sorted(df['fuel'].unique()))
    with col2:
        engine_power = st.slider("Engine power (hp)", 45, 1200, 130)
        
    # === 3. USAGE & MILEAGE ===
    col1, col2 = st.columns(2)
    with col1:
        first_reg_date = st.date_input("First registration", 
                                     value=pd.Timestamp.now() - pd.DateOffset(years=3))
    with col2:
        mileage = st.slider("Mileage (km)", 0, 200000, 50000)

    # === 4. OPTIONS ===
    st.markdown("**Options**")
    opt1, opt2, opt3, opt4, opt5 = st.columns(5)
    with opt1: has_air_conditioning = st.toggle("A/C", value=True)
    with opt2: automatic = st.toggle("Auto")
    with opt3: has_gps = st.toggle("GPS", value=True)
    with opt4: has_speed_regulator = st.toggle("Speed reg.", value=True)
    with opt5: winter_tires = st.toggle("Winter tires")

        
    # Submit
    submit = st.form_submit_button("Predict Price", use_container_width=True)

if submit:
    with st.spinner(" Predicting..."):
        try:
            features = {
                "brand": brand,
                "mileage": mileage,
                "date_of_first_registration": first_reg_date.year,  # Year only
                "engine_power": engine_power,
                "fuel": fuel,
                "paint_color": paint_color,
                "car_type": car_type,
                "has_gps": has_gps,
                "has_air_conditioning": has_air_conditioning,
                "automatic": automatic,          
                "has_speed_regulator": has_speed_regulator,
                "winter_tires": winter_tires
            }
            
            resp = requests.post(FASTAPI_URL, json=features)
            prediction = resp.json().get("prediction")

            if prediction:
                st.success(f"**Estimated daily rental price:** €{prediction:.2f}")
                features.update({
                "date_of_first_registration": first_reg_date,
                "daily_rental_price_predict": prediction
            })
                write_on_db(pd.DataFrame.from_dict([features]))
                st.success("Saved to database")

            else:
                st.error("No prediction returned")

        except Exception as e:
            st.error(f"Prediction error: {str(e)}")

with st.expander("latest estimates", expanded=False):
    st.dataframe(
        df_prediction, 
        use_container_width=True,
        column_config={
            "created_at": st.column_config.DatetimeColumn(
                "created_at",
                format="DD-MM-YYYY H:M:S"
            )
        }
    ) 