import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Price Controls", page_icon="🏷️", layout="wide")
st.title("Price Controls")
st.info("This module explores how price ceilings and price floors can create shortages or surpluses.")
st.write("Explore how price ceilings and price floors affect market outcomes.")

# sliders
a = st.slider("Demand intercept", 50.0, 200.0, 100.0)
b = st.slider("Demand slope", 0.1, 5.0, 1.0)

c = st.slider("Supply intercept", 0.0, 100.0, 20.0)
d = st.slider("Supply slope", 0.1, 5.0, 1.0)

control_type = st.selectbox("Control type", ["Price Ceiling", "Price Floor"])
control_price = st.slider("Control price", 0.0, 100.0, 20.0)

# prevent division error
if (b + d) == 0:
    st.error("Invalid slopes: demand and supply slopes cannot cancel each other.")
    st.stop()

# equilibrium
p_eq = (a - c) / (b + d)
q_eq = a - b * p_eq

# quantities at controlled price
q_d_control = a - b * control_price
q_s_control = c + d * control_price

# avoid negative quantities
q_d_control = max(0, q_d_control)
q_s_control = max(0, q_s_control)

binding = False
market_effect = ""
imbalance = 0

if control_type == "Price Ceiling":
    if control_price < p_eq:
        binding = True
        imbalance = q_d_control - q_s_control
        market_effect = f"Shortage: {imbalance:.2f}"
    else:
        market_effect = "This price ceiling is not binding."

elif control_type == "Price Floor":
    if control_price > p_eq:
        binding = True
        imbalance = q_s_control - q_d_control
        market_effect = f"Surplus: {imbalance:.2f}"
    else:
        market_effect = "This price floor is not binding."

# display results
st.subheader("Market Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Free Market")
    st.write(f"**Equilibrium Price:** {p_eq:.2f}")
    st.write(f"**Equilibrium Quantity:** {q_eq:.2f}")

with col2:
    st.markdown("### With Price Control")
    st.write(f"**Control Type:** {control_type}")
    st.write(f"**Control Price:** {control_price:.2f}")
    st.write(f"**Quantity Demanded:** {q_d_control:.2f}")
    st.write(f"**Quantity Supplied:** {q_s_control:.2f}")
    st.write(f"**Result:** {market_effect}")

if binding:
    st.warning("This price control is binding, so it changes the market outcome.")
else:
    st.info("This price control is not binding, so the market stays at equilibrium.")

# graph
max_price = max(20, p_eq * 2, control_price * 2)
prices = np.linspace(0, max_price, 200)

q_d = a - b * prices
q_s = c + d * prices

fig, ax = plt.subplots(figsize=(8, 6))

ax.plot(q_d, prices, label="Demand")
ax.plot(q_s, prices, label="Supply")

# equilibrium point
ax.scatter([q_eq], [p_eq], color="red")
ax.annotate(
    f"E ({q_eq:.1f}, {p_eq:.1f})",
    (q_eq, p_eq),
    textcoords="offset points",
    xytext=(10, 10),
    ha="left"
)

# control line
ax.axhline(control_price, color="purple", linestyle="--", label=control_type)

if binding:
    ax.scatter([q_d_control], [control_price], color="green")
    ax.annotate(
        f"Qd ({q_d_control:.1f})",
        (q_d_control, control_price),
        textcoords="offset points",
        xytext=(10, 10),
        ha="left"
    )

    ax.scatter([q_s_control], [control_price], color="orange")
    ax.annotate(
        f"Qs ({q_s_control:.1f})",
        (q_s_control, control_price),
        textcoords="offset points",
        xytext=(10, -15),
        ha="left"
    )

ax.set_title("Price Controls in a Market")
ax.set_xlabel("Quantity")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)

st.subheader("What this means")
if control_type == "Price Ceiling":
    st.write(
        "A binding price ceiling is set below equilibrium and creates a shortage because quantity demanded exceeds quantity supplied."
    )
else:
    st.write(
        "A binding price floor is set above equilibrium and creates a surplus because quantity supplied exceeds quantity demanded."
    )
st.markdown("---")
st.subheader("Next Step")
st.write("Explore elasticity to understand why different markets react differently.")
st.page_link("pages/4_Elasticity_Explorer.py", label="Go to Elasticity Explorer", icon="📊")
st.caption("EconLab • Interactive Economics Simulator")