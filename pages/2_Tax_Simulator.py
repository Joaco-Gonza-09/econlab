import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Tax Simulator", page_icon="💰", layout="wide")

st.title("Tax Simulator")
st.info("This module shows how a per-unit tax changes prices, quantity traded, tax revenue, and tax burden.")
st.write("Explore how a per-unit tax changes market outcomes.")

# sliders
a = st.slider("Demand intercept", 50.0, 200.0, 100.0)
b = st.slider("Demand slope", 0.1, 5.0, 1.0)

c = st.slider("Supply intercept", 0.0, 100.0, 20.0)
d = st.slider("Supply slope", 0.1, 5.0, 1.0)

tax = st.slider("Per-unit tax", 0.0, 30.0, 5.0)

if (b + d) == 0:
    st.error("Invalid slopes: demand and supply slopes cannot cancel each other.")
    st.stop()

# original equilibrium
p_eq = (a - c) / (b + d)
q_eq = a - b * p_eq

# equilibrium with tax
p_buyer = (a - c + d * tax) / (b + d)
p_seller = p_buyer - tax
q_tax = a - b * p_buyer

# prevent negative quantity
if q_tax < 0:
    st.warning("Tax is too high — quantity traded becomes zero or negative.")
    q_tax = 0

tax_revenue = tax * q_tax
deadweight_loss = 0.5 * (q_eq - q_tax) * tax

# surplus calculations
demand_intercept_price = a / b
supply_intercept_price = -c / d

consumer_surplus_before = 0.5 * q_eq * (demand_intercept_price - p_eq)
producer_surplus_before = 0.5 * q_eq * (p_eq - supply_intercept_price)

consumer_surplus_after = 0.5 * q_tax * (demand_intercept_price - p_buyer)
producer_surplus_after = 0.5 * q_tax * (p_seller - supply_intercept_price)

total_surplus_after = consumer_surplus_after + producer_surplus_after + tax_revenue
total_surplus_before = consumer_surplus_before + producer_surplus_before
welfare_loss = total_surplus_before - total_surplus_after

# tax incidence
consumer_burden = p_buyer - p_eq
producer_burden = p_eq - p_seller

# display results
st.subheader("Market Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Before Tax")
    st.write(f"**Equilibrium Price:** {p_eq:.2f}")
    st.write(f"**Equilibrium Quantity:** {q_eq:.2f}")
    st.write(f"**Consumer Surplus:** {consumer_surplus_before:.2f}")
    st.write(f"**Producer Surplus:** {producer_surplus_before:.2f}")

with col2:
    st.markdown("### After Tax")
    st.write(f"**Buyer Price:** {p_buyer:.2f}")
    st.write(f"**Seller Price:** {p_seller:.2f}")
    st.write(f"**Quantity Traded:** {q_tax:.2f}")
    st.write(f"**Consumer Surplus:** {consumer_surplus_after:.2f}")
    st.write(f"**Producer Surplus:** {producer_surplus_after:.2f}")
    st.write(f"**Tax Revenue:** {tax_revenue:.2f}")
    st.write(f"**Deadweight Loss:** {deadweight_loss:.2f}")
    st.metric("Total Surplus After Tax", f"{total_surplus_after:.2f}")

st.subheader("Tax Incidence")

col3, col4 = st.columns(2)

with col3:
    st.write(f"**Consumer burden:** {consumer_burden:.2f}")

with col4:
    st.write(f"**Producer burden:** {producer_burden:.2f}")
if consumer_burden > producer_burden:
    st.info("Consumers bear more of the tax burden in this market.")
elif producer_burden > consumer_burden:
    st.info("Producers bear more of the tax burden in this market.")
else:
    st.info("Consumers and producers share the tax burden equally in this market.")
if b < d:
    st.caption("Demand is relatively inelastic, so consumers bear more of the tax.")
elif d < b:
    st.caption("Supply is relatively inelastic, so producers bear more of the tax.")
else:
    st.caption("Demand and supply have similar elasticity, so the burden is shared.")

st.subheader("Welfare Summary")

col5, col6, col7 = st.columns(3)

with col5:
    st.metric("Total Surplus Before Tax", f"{total_surplus_before:.2f}")

with col6:
    st.metric("Total Surplus After Tax", f"{total_surplus_after:.2f}")

with col7:
    st.metric("Welfare Lost", f"{welfare_loss:.2f}")
if welfare_loss > 0:
    st.warning("The tax reduces total welfare because some beneficial trades no longer occur.")
else:
    st.info("With zero tax, total welfare is not reduced.")

# graph
max_price = max(20, p_eq * 2, p_buyer * 2)
prices = np.linspace(0, max_price, 200)

q_d = a - b * prices
q_s = c + d * prices
q_s_tax = c + d * (prices - tax)

fig, ax = plt.subplots(figsize=(8, 6))

ax.plot(q_d, prices, label="Demand")
ax.plot(q_s, prices, label="Supply")
ax.plot(q_s_tax, prices, label="Supply with Tax", linestyle="--")

# original equilibrium
ax.scatter([q_eq], [p_eq], color="red")
ax.annotate(
    f"E ({q_eq:.1f}, {p_eq:.1f})",
    (q_eq, p_eq),
    textcoords="offset points",
    xytext=(10, 10),
    ha="left"
)

# taxed equilibrium points
ax.scatter([q_tax], [p_buyer], color="green")
ax.annotate(
    f"Buyer ({q_tax:.1f}, {p_buyer:.1f})",
    (q_tax, p_buyer),
    textcoords="offset points",
    xytext=(10, 10),
    ha="left"
)

ax.scatter([q_tax], [p_seller], color="purple")
ax.annotate(
    f"Seller ({q_tax:.1f}, {p_seller:.1f})",
    (q_tax, p_seller),
    textcoords="offset points",
    xytext=(10, -15),
    ha="left"
)

# tax wedge line
ax.vlines(q_tax, p_seller, p_buyer, colors="gray", linestyles="dotted", label="Tax wedge")
# deadweight loss triangle
if q_tax < q_eq:
    demand_price_at_q_tax = (a - q_tax) / b
    supply_price_at_q_tax = (q_tax - c) / d

    ax.fill(
        [q_tax, q_eq, q_tax],
        [demand_price_at_q_tax, p_eq, supply_price_at_q_tax],
        alpha=0.3,
        label="Deadweight Loss"
    )

ax.set_title("Effect of a Per-Unit Tax")
ax.set_xlabel("Quantity")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)

st.subheader("What this means")
st.write(
    "A per-unit tax creates a wedge between the price buyers pay and the price sellers receive. "
    "As the tax increases, quantity traded falls, consumer surplus and producer surplus shrink, "
    "the government collects tax revenue, and some total welfare disappears as deadweight loss."
)
st.info(
    "After tax, total surplus is equal to consumer surplus + producer surplus + tax revenue. "
    "Deadweight loss is the part of total welfare that the market loses because fewer mutually beneficial trades happen."
)
if deadweight_loss > 0:
    st.info("Because the tax reduces quantity traded, the market loses some total welfare.")
else:
    st.info("With zero tax, there is no deadweight loss.")

st.markdown("---")
st.subheader("Next Step")
st.write("Compare taxes with another common intervention: price controls.")
st.page_link("pages/3_Price_Controls.py", label="Go to Price Controls", icon="🏷️")

st.caption("EconLab • Interactive Economics Simulator")