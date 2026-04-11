import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Shock Simulator", page_icon="⚡", layout="wide")

st.title("Shock Simulator")
st.write("Explore how shifts in demand and supply change equilibrium price and quantity.")

st.info(
    "This module shows how markets respond when demand or supply increases or decreases."
)

# base sliders
a = st.slider("Demand intercept", 50.0, 200.0, 100.0)
b = st.slider("Demand slope", 0.1, 5.0, 1.0)

c = st.slider("Supply intercept", 0.0, 100.0, 20.0)
d = st.slider("Supply slope", 0.1, 5.0, 1.0)

# shock controls
st.subheader("Shock Controls")

demand_shock_type = st.selectbox(
    "Demand shock",
    ["None", "Increase in Demand", "Decrease in Demand"]
)

demand_shock_size = st.slider("Demand shock size", 0.0, 50.0, 10.0)

supply_shock_type = st.selectbox(
    "Supply shock",
    ["None", "Increase in Supply", "Decrease in Supply"]
)

supply_shock_size = st.slider("Supply shock size", 0.0, 50.0, 10.0)

# original equilibrium
if (b + d) == 0:
    st.error("Invalid slopes: demand and supply slopes cannot cancel each other.")
    st.stop()

p_eq = (a - c) / (b + d)
q_eq = a - b * p_eq

# apply shocks
a_new = a
c_new = c

if demand_shock_type == "Increase in Demand":
    a_new = a + demand_shock_size
elif demand_shock_type == "Decrease in Demand":
    a_new = a - demand_shock_size

if supply_shock_type == "Increase in Supply":
    c_new = c + supply_shock_size
elif supply_shock_type == "Decrease in Supply":
    c_new = c - supply_shock_size

# new equilibrium
p_new = (a_new - c_new) / (b + d)
q_new = a_new - b * p_new

# display results
st.subheader("Market Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Original Equilibrium")
    st.write(f"**Price:** {p_eq:.2f}")
    st.write(f"**Quantity:** {q_eq:.2f}")

with col2:
    st.markdown("### New Equilibrium")
    st.write(f"**Price:** {p_new:.2f}")
    st.write(f"**Quantity:** {q_new:.2f}")

price_change = p_new - p_eq
quantity_change = q_new - q_eq

st.subheader("Change in Equilibrium")

col3, col4 = st.columns(2)

with col3:
    st.write(f"**Change in Price:** {price_change:.2f}")

with col4:
    st.write(f"**Change in Quantity:** {quantity_change:.2f}")

# graph
max_price = max(20, p_eq * 2, p_new * 2)
prices = np.linspace(0, max_price, 200)

q_d_old = a - b * prices
q_s_old = c + d * prices

q_d_new = a_new - b * prices
q_s_new = c_new + d * prices

fig, ax = plt.subplots(figsize=(8, 6))

# original curves
ax.plot(q_d_old, prices, label="Original Demand")
ax.plot(q_s_old, prices, label="Original Supply")

# shifted curves
if demand_shock_type != "None":
    ax.plot(q_d_new, prices, linestyle="--", label="Shifted Demand")

if supply_shock_type != "None":
    ax.plot(q_s_new, prices, linestyle="--", label="Shifted Supply")

# equilibrium points
ax.scatter([q_eq], [p_eq], color="red")
ax.annotate(
    f"Original E ({q_eq:.1f}, {p_eq:.1f})",
    (q_eq, p_eq),
    textcoords="offset points",
    xytext=(10, 10),
    ha="left"
)

ax.scatter([q_new], [p_new], color="green")
ax.annotate(
    f"New E ({q_new:.1f}, {p_new:.1f})",
    (q_new, p_new),
    textcoords="offset points",
    xytext=(10, -15),
    ha="left"
)

ax.set_title("Market Shocks and Equilibrium")
ax.set_xlabel("Quantity")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)

# interpretation
st.subheader("What this means")

if demand_shock_type == "Increase in Demand" and supply_shock_type == "None":
    st.write(
        "An increase in demand shifts the demand curve to the right, raising both equilibrium price and quantity."
    )
elif demand_shock_type == "Decrease in Demand" and supply_shock_type == "None":
    st.write(
        "A decrease in demand shifts the demand curve to the left, lowering both equilibrium price and quantity."
    )
elif supply_shock_type == "Increase in Supply" and demand_shock_type == "None":
    st.write(
        "An increase in supply shifts the supply curve to the right, lowering equilibrium price and raising quantity."
    )
elif supply_shock_type == "Decrease in Supply" and demand_shock_type == "None":
    st.write(
        "A decrease in supply shifts the supply curve to the left, raising equilibrium price and lowering quantity."
    )
elif demand_shock_type == "None" and supply_shock_type == "None":
    st.write(
        "No shocks were applied, so the market remains at its original equilibrium."
    )
else:
    st.write(
        "When both demand and supply shift at the same time, the final effect depends on the size and direction of each shock."
    )

st.markdown("---")
st.subheader("Explore More")
st.page_link("pages/1_Supply_and_Demand.py", label="Back to Supply and Demand", icon="📉")

st.caption("EconLab • Interactive Economics Simulator")