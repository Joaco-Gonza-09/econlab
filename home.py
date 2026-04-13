import streamlit as st

st.set_page_config(page_title="EconLab", page_icon="📈", layout="wide")

st.title("EconLab")
st.subheader("Interactive Economics Simulator")

st.write(
    "Welcome to EconLab. This app lets you explore key economics concepts "
    "through interactive simulations."
)

st.markdown("## Explore Modules")

col1, col2 = st.columns(2)

with col1:
    st.page_link("pages/1_Supply_and_Demand.py", label="Supply and Demand", icon="📉")
    st.write("Explore equilibrium and how markets reach balance.")

    st.page_link("pages/2_Tax_Simulator.py", label="Tax Simulator", icon="💰")
    st.write("See how taxes affect prices and quantity traded.")

with col2:
    st.page_link("pages/3_Price_Controls.py", label="Price Controls", icon="🏷️")
    st.write("Understand price ceilings, floors, shortages, and surpluses.")

    st.page_link("pages/4_Elasticity_Explorer.py", label="Elasticity Explorer", icon="📊")
    st.write("Compare elastic vs inelastic markets.")
   
    st.page_link("pages/5_Shock_Simulator.py", label="Shock Simulator", icon="⚡")
    st.write("See how shifts in supply and demand change equilibrium.")
st.markdown("---")

st.markdown("## About EconLab")
st.write(
    "EconLab is designed to make economics visual and interactive. "
    "Instead of just reading theory, you can change variables and instantly "
    "see how markets respond."
)
