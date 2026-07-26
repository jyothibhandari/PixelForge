import streamlit as st
from utils import get_budget

st.title("💰 Budget Dashboard")

brand = st.text_input("Brand", "PixelForge")

if st.button("Check"):
    result = get_budget(brand)

    st.metric(label="Monthly Spend", value=f"${result['monthly_spend']}")
