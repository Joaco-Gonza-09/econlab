import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Elasticity Explorer", page_icon="📊", layout="wide")

st.title("Elasticity Explorer")
st.info("This module shows how responsiveness to price changes affects market outcomes and tax incidence.")
st.write("Explore how slope affects demand, supply, and likely tax incidence.")

# sliders
a = st.slider("Demand intercept", 50.0, 200.0, 100.0)
b = st.slider("Demand slope", 0.1, 5.0, 1.0)

c = st.slider("Supply intercept", 0.0, 100.0, 20.0)
d = st.slider("Supply slope", 0.1, 5.0, 1.0)

# prevent division error
if (b + d) == 0:
    st.error("Invalid slopes: demand and supply slopes cannot cancel each other.")
    st.stop()

# equilibrium
p_eq = (a - c) / (b + d)
q_eq = a - b * p_eq

# graph data
prices = np.linspace(0, max(20, p_eq * 2), 200)
q_d = a - b * prices
q_s = c + d * prices

fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(q_d, prices, label="Demand")
ax.plot(q_s, prices, label="Supply")
ax.scatter([q_eq], [p_eq], color="red")

ax.annotate(
    f"E ({q_eq:.1f}, {p_eq:.1f})",
    (q_eq, p_eq),
    textcoords="offset points",
    xytext=(10, 10),
    ha="left"
)

ax.set_title("Elasticity and Market Curves")
ax.set_xlabel("Quantity")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)

# elasticity interpretation
st.subheader("Elasticity Interpretation")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Demand")
    if b < 1.5:
        st.write("Demand is relatively **inelastic**.")
    elif b > 3.5:
        st.write("Demand is relatively **elastic**.")
    else:
        st.write("Demand has **moderate elasticity**.")

with col2:
    st.markdown("### Supply")
    if d < 1.5:
        st.write("Supply is relatively **inelastic**.")
    elif d > 3.5:
        st.write("Supply is relatively **elastic**.")
    else:
        st.write("Supply has **moderate elasticity**.")

st.subheader("Likely Tax Incidence")

if b < d:
    st.info("Demand is more inelastic than supply, so consumers are likely to bear more of the tax burden.")
elif d < b:
    st.info("Supply is more inelastic than demand, so producers are likely to bear more of the tax burden.")
else:
    st.info("Demand and supply have similar elasticity, so the tax burden is likely to be shared more evenly.")

st.subheader("What this means")
st.write(
    "Elasticity describes how strongly buyers or sellers respond to changes in price. "
    "When one side of the market is less responsive, that side usually bears more of the tax burden."
)
st.markdown("---")
st.subheader("Explore More")
st.write("Go back to earlier modules to see how elasticity affects taxes and market outcomes.")
col1, col2 = st.columns(2)

with col1:
    st.page_link("pages/2_Tax_Simulator.py", label="Back to Tax Simulator", icon="💰")

with col2:
    st.page_link("pages/1_Supply_and_Demand.py", label="Back to Supply and Demand", icon="📉")

st.caption("EconLab • Interactive Economics Simulator")