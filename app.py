import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import time

# 🔧 Page Setup
st.set_page_config(page_title="QueueSim", layout="wide")

# 🎨 PREMIUM CSS
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #f8fafc, #eef2ff);
}
.block-container {
    max-width: 420px;
    margin: auto;
}
.header {
    font-size: 32px;
    font-weight: bold;
    color: #111827;
}
.card {
    background: white;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 6px 20px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}
.sub {
    color: #6b7280;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# 🏷️ HEADER
st.markdown('<div class="header">🛒 QueueSim</div>', unsafe_allow_html=True)
st.markdown('<p class="sub"><b>Supermarket Simulation</b> using <i>M/M/c Model</i></p>', unsafe_allow_html=True)

st.markdown("---")

# 📘 DESCRIPTION
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📘 Description")

st.write("""
**This project simulates a supermarket checkout system.**

👉 Customers arrive randomly  
👉 Cashiers serve customers  
👉 Waiting time depends on system load  

*Goal: Reduce waiting time & improve efficiency*
""")
st.markdown('</div>', unsafe_allow_html=True)

# 📋 INSTRUCTIONS
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📋 Instructions")

st.write("""
**1. Adjust sliders below**  
**2. Observe graph changes**  
**3. Watch live simulation**  

*Tip: Increase cashiers to reduce waiting time*
""")
st.markdown('</div>', unsafe_allow_html=True)

# 🎛️ CONTROL PANEL (HOME PE 🔥)
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### ⚙️ Control Panel")

col1, col2, col3 = st.columns(3)

arrival_rate = col1.slider("Arrival Rate (λ)", 1.0, 8.0, 1.5)
service_rate = col2.slider("Service Rate (μ)", 1.0, 8.0, 2.0)
servers = col3.slider("Cashiers (c)", 1, 6, 3)

st.markdown('</div>', unsafe_allow_html=True)

# 📈 GRAPH WITH 3 LINES
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📈 Waiting Time Comparison")

x = np.linspace(0.1, 0.95, 50)

y1 = x / (1 * service_rate - arrival_rate + 1)
y2 = x / (2 * service_rate - arrival_rate + 1)
y3 = x / (3 * service_rate - arrival_rate + 1)

fig, ax = plt.subplots()

ax.plot(x, y1, label="1 Cashier", linewidth=2)
ax.plot(x, y2, label="2 Cashiers", linewidth=2)
ax.plot(x, y3, label="3 Cashiers", linewidth=2)

ax.fill_between(x, y1, alpha=0.1)
ax.fill_between(x, y2, alpha=0.1)
ax.fill_between(x, y3, alpha=0.1)

ax.set_title("Waiting Time vs Utilization")
ax.set_xlabel("Utilization")
ax.set_ylabel("Waiting Time")

ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)

st.pyplot(fig)
st.markdown('</div>', unsafe_allow_html=True)

# 🚶 MOVING CUSTOMERS
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 🚶 Live Customer Movement")

placeholder = st.empty()
customers = ["🧍", "🧍‍♂️", "🧍‍♀️", "🧑"]

for i in range(len(customers)):
    queue = " ".join(customers[:i+1])
    placeholder.markdown(f"**Queue:** {queue} ➡️ 🛒 ➡️ 💳")
    time.sleep(0.5)

for i in range(len(customers)):
    queue = " ".join(customers[i+1:])
    placeholder.markdown(f"**Serving...** {queue} ➡️ 🛒 ➡️ 💳")
    time.sleep(0.5)

st.markdown('</div>', unsafe_allow_html=True)

# 🛒 CASHIER UI
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 🛒 Cashier Stations")

col1, col2, col3 = st.columns(3)

col1.markdown("🟢 **C1**\nServing")
col2.markdown("🟡 **C2**\nBusy")
col3.markdown("⚪ **C3**\nIdle")

st.markdown("**Waiting Queue: 0 Customers**")
st.markdown("*Queue is clear*")

st.markdown('</div>', unsafe_allow_html=True)

# 📊 STATUS
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📊 System Status")

utilization = arrival_rate / (servers * service_rate)

if utilization < 0.7:
    st.success("✅ **System stable — queue clears efficiently**")
elif utilization < 0.9:
    st.warning("⚠️ *Moderate load detected*")
else:
    st.error("❌ **High load — increase cashiers**")

st.markdown('</div>', unsafe_allow_html=True)

# 📘 THEORY
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📘 M/M/c Theory")

st.write("""
**M/M/c Model:**

• M → Poisson arrivals  
• M → Exponential service  
• c → Multiple servers  

👉 More load → more waiting  
👉 More cashiers → faster checkout  
""")

st.markdown('</div>', unsafe_allow_html=True)

# 🧾 FOOTER
st.markdown("---")
st.markdown("<center><b>Developed by Arpita</b></center>", unsafe_allow_html=True)