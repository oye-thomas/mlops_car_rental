import streamlit as st

pg = st.navigation([
    st.Page("pages/home.py", title="Home", default=True),
    st.Page("pages/eda.py", title="EDA"),
    st.Page("pages/estimator.py", title="Estimator"),
])
pg.run()
