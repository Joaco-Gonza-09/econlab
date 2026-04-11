import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("EconLab - First Test")
st.info("This module shows how buyers and sellers interact to determine equilibrium price and quantity.")

# sliders
a = st.slider("Demand intercept", 50.0, 200.0, 100.0)
b = st.slider("Demand slope", 0.1, 5.0, 1.0)

c = st.slider("Supply intercept", 0.0, 100.0, 20.0)
d = st.slider("Supply slope", 0.1, 5.0, 1.0)

# equilibrium
p_eq = (a - c) / (b + d)
q_eq = a - b * p_eq

st.write(f"Equilibrium Price: {p_eq:.2f}")
st.write(f"Equilibrium Quantity: {q_eq:.2f}")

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
ax.set_title("Supply and Demand")
ax.set_xlabel("Quantity")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)
st.subheader("What this means")
st.write(
    "The equilibrium is where the quantity consumers want to buy equals the quantity producers want to sell."
)
st.caption("EconLab • Interactive Economics Simulator")