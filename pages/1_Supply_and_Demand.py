import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Supply and Demand")
st.info("This module shows how buyers and sellers interact to determine equilibrium price and quantity.")

# sliders
a = st.slider("Demand intercept", 50.0, 200.0, 100.0)
b = st.slider("Demand slope", 0.1, 5.0, 1.0)

c = st.slider("Supply intercept", 0.0, 100.0, 20.0)
d = st.slider("Supply slope", 0.1, 5.0, 1.0)

# equilibrium
p_eq = (a - c) / (b + d)
q_eq = a - b * p_eq
# surplus calculations
demand_intercept_price = a / b
supply_intercept_price = -c / d

consumer_surplus = 0.5 * q_eq * (demand_intercept_price - p_eq)
producer_surplus = 0.5 * q_eq * (p_eq - supply_intercept_price)
total_surplus = consumer_surplus + producer_surplus

st.write(f"Equilibrium Price: {p_eq:.2f}")
st.write(f"Equilibrium Quantity: {q_eq:.2f}")
st.write(f"**Consumer Surplus:** {consumer_surplus:.2f}")
st.write(f"**Producer Surplus:** {producer_surplus:.2f}")
st.metric("Total Surplus", f"{total_surplus:.2f}")

# graph
prices = np.linspace(0, p_eq * 2, 100)
q_d = a - b * prices
q_s = c + d * prices

fig, ax = plt.subplots()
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
# shade consumer surplus
ax.fill_between(
    [0, q_eq],
    [demand_intercept_price, p_eq],
    [p_eq, p_eq],
    alpha=0.3,
    label="Consumer Surplus"
)

# shade producer surplus
ax.fill_between(
    [0, q_eq],
    [supply_intercept_price, p_eq],
    [p_eq, p_eq],
    alpha=0.3,
    label="Producer Surplus"
)
ax.set_title("Supply and Demand")
ax.set_xlabel("Quantity")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)
st.subheader("What this means")
st.write(
    "The equilibrium is where quantity demanded equals quantity supplied. "
    "Consumer surplus measures the benefit buyers receive when they pay less than what they were willing to pay. "
    "Producer surplus measures the benefit sellers receive when they sell above their minimum acceptable price. "
    "Total surplus is the sum of consumer and producer surplus, and it represents the total gains from trade in the market."
)

st.markdown("---")
st.subheader("Next Step")
st.write("Now explore how government intervention changes market outcomes.")
st.page_link("pages/2_Tax_Simulator.py", label="Go to Tax Simulator", icon="💰")

st.caption("EconLab • Interactive Economics Simulator")