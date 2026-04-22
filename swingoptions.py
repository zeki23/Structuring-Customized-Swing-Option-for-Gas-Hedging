import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
import time
from datetime import datetime

# --------------------------------------------------------------
# Page configuration
# --------------------------------------------------------------
st.set_page_config(
    page_title="Gas Swing Option - Zeki & GazNormandie",
    page_icon="⚡",
    layout="wide"
)

# --------------------------------------------------------------
# CSS Style
# --------------------------------------------------------------
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #0f2b3d, #1a4a6f);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .story-box {
        background-color: #f8fafc;
        padding: 1.2rem;
        border-radius: 10px;
        border-left: 5px solid #f5a623;
        margin-bottom: 1.2rem;
    }
    .client-card {
        background-color: #eef2ff;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #cbd5e1;
    }
    .scenario-card {
        background-color: #f8fafc;
        padding: 0.8rem;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #e2e8f0;
    }
    .footer {
        background: linear-gradient(135deg, #0f2b3d, #1a4a6f);
        padding: 1.2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-top: 1rem;
    }
    .risk-badge {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: bold;
    }
    .risk-low { background-color: #10b981; color: white; }
    .risk-medium { background-color: #f5a623; color: white; }
    .risk-high { background-color: #dc2626; color: white; }
    .stButton > button {
        background-color: #f5a623;
        color: #0f172a;
        font-weight: bold;
        border: none;
        border-radius: 8px;
    }
    .stButton > button:hover {
        background-color: #e09510;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------------------
# HEADER
# --------------------------------------------------------------
st.markdown("""
<div class="main-header">
    <h1 style="margin: 0; color: white;">⚡ Natural Gas Swing Option</h1>
    <p style="margin: 0.3rem 0; font-size: 1rem; color: white;">Tailor-made structure designed by <strong style="color: #f5a623;">Zeki</strong> for <strong style="color: #f5a623;">GazNormandie</strong></p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------------------
# STORY
# --------------------------------------------------------------
col_left, col_right = st.columns([2, 1])

with col_left:
    st.markdown("""
    <div class="story-box">
        <h3 style="color: #1a4a6f;">📖 The Challenge of GazNormandie</h3>
        <p style="color: #1e293b;">GazNormandie supplies <strong>300,000 customers</strong> in Normandy. Its main vulnerability: <strong>weather</strong>.</p>
        <ul style="color: #1e293b;">
            <li>❄️ <strong>Very cold winter</strong> → consumption +30% → risk of expensive spot purchases</li>
            <li>☀️ <strong>Very mild winter</strong> → consumption -20% → risk of Take-or-Pay penalties</li>
        </ul>
        <p style="color: #1e293b;"><strong>Zeki</strong> proposes a <strong>Swing Option</strong> with:</p>
        <ul style="color: #1e293b;">
            <li>🎯 10 swing rights over 1 month</li>
            <li>📊 Adjustable volume between <strong>80% and 120%</strong> of nominal</li>
            <li>⚠️ Take-or-Pay penalty if consumption &lt; 80%</li>
            <li>📈 Price model: <strong>Ornstein-Uhlenbeck</strong> (mean-reversion)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div class="client-card">
        <h3 style="color: #1a4a6f;">🏢 Client</h3>
        <p style="font-size: 1.3rem; font-weight: bold; color: #0f172a;">GazNormandie</p>
        <p style="color: #f5a623;">Regional Distributor</p>
        <hr>
        <h3 style="color: #1a4a6f;">👨‍💼 Structurer</h3>
        <p style="font-size: 1.3rem; font-weight: bold; color: #0f172a;">Zeki</p>
        <p style="color: #f5a623;">Energy Derivatives</p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------------------
# PARAMETERS
# --------------------------------------------------------------
st.markdown("---")
st.markdown("### ⚙️ Contract Configuration")

col1, col2, col3, col4 = st.columns(4)

with col1:
    S0 = st.number_input("💰 Spot Price ($)", value=3.20, step=0.10)
    K = st.number_input("🎯 Strike K ($)", value=3.20, step=0.10)
    
with col2:
    vol = st.number_input("📊 Volatility σ", value=0.30, step=0.01)
    r = st.number_input("🏦 Rate r", value=0.02, step=0.01)
    
with col3:
    kappa = st.number_input("🔄 Mean-rev κ", value=0.50, step=0.10)
    theta = st.number_input("📈 Mean θ ($)", value=3.20, step=0.10)
    
with col4:
    swings = st.number_input("🎯 Nb of swings", value=10, step=1, min_value=1)
    ToP_rate = st.number_input("⚠️ ToP rate", value=0.10, step=0.05)

col5, col6, col7 = st.columns(3)

with col5:
    Q_min_pct = st.number_input("📉 Q_min (%)", value=80, step=5) / 100.0
    
with col6:
    Q_max_pct = st.number_input("📈 Q_max (%)", value=120, step=5) / 100.0
    
with col7:
    T_months = st.number_input("📅 Maturity (months)", value=1.0, step=0.5) / 12.0

col8, col9 = st.columns(2)

with col8:
    N_paths = st.selectbox("🔢 MC Paths", [500, 1000, 2000], index=1)
    
with col9:
    N_steps = st.selectbox("⏱️ Time steps", [20, 30, 50], index=1)

run_button = st.button("🚀 Run simulation", type="primary", use_container_width=True)

# --------------------------------------------------------------
# FUNCTIONS
# --------------------------------------------------------------
def generate_ou_paths(S0, kappa, theta, sigma, T, N_steps, N_paths):
    """Generate Ornstein-Uhlenbeck paths"""
    dt = T / N_steps
    paths = np.zeros((N_paths, N_steps + 1))
    paths[:, 0] = S0
    for t in range(1, N_steps + 1):
        dW = np.random.normal(0, np.sqrt(dt), N_paths)
        paths[:, t] = paths[:, t-1] + kappa * (theta - paths[:, t-1]) * dt + sigma * dW
        paths[:, t] = np.maximum(paths[:, t], 0.01)
    return paths

def price_swing_lsmc(paths, K, r, T, N_steps, swings, Q_min, Q_max, ToP_rate):
    """Swing option pricing with LSMC"""
    N_paths, N = paths.shape
    dt = T / N_steps
    discount = np.exp(-r * dt)
    
    vol_nominal_step = 1.0 / N_steps
    Q_min_step = Q_min * vol_nominal_step
    Q_max_step = Q_max * vol_nominal_step
    
    Q_opt = np.zeros((N_paths, N_steps))
    continuation = np.zeros((N_paths, N_steps + 1))
    
    # Backward induction
    for t in range(N_steps-1, -1, -1):
        S_t = paths[:, t]
        payoff_immediate = np.maximum(K - S_t, 0) * Q_max_step
        
        # Polynomial regression
        X = S_t.reshape(-1, 1)
        poly = PolynomialFeatures(degree=2, include_bias=False)
        X_poly = poly.fit_transform(X)
        model = LinearRegression()
        model.fit(X_poly, continuation[:, t+1] * discount)
        expected_continuation = model.predict(X_poly)
        
        exercise = payoff_immediate > expected_continuation
        Q_opt[:, t] = np.where(exercise, Q_max_step, Q_min_step)
        continuation[:, t] = np.where(exercise, payoff_immediate, expected_continuation)
    
    # Max swing constraint
    benefit = np.maximum(K - paths[:, :-1], 0) * (Q_max_step - Q_min_step)
    for path in range(N_paths):
        indices = np.argsort(benefit[path])[::-1]
        if len(indices) > swings:
            for idx in indices[swings:]:
                Q_opt[path, idx] = Q_min_step
    
    # Payoff calculation
    payoff_total = np.zeros(N_paths)
    for path in range(N_paths):
        for t in range(N_steps):
            payoff_total[path] += np.maximum(K - paths[path, t], 0) * Q_opt[path, t] * (discount ** t)
    
    # Take-or-Pay penalty
    total_vol_used = np.sum(Q_opt, axis=1)
    total_min_required = Q_min
    penalty = np.maximum(total_min_required - total_vol_used, 0) * K * ToP_rate
    
    payoff_final = payoff_total - penalty
    value = np.mean(payoff_final)
    std_error = np.std(payoff_final) / np.sqrt(N_paths)
    
    return value, std_error, Q_opt, payoff_final, total_vol_used

def compute_greeks(S0, K, r, T, N_steps, swings, Q_min, Q_max, ToP_rate, vol, kappa, theta, eps=0.01):
    """Compute Delta and Vega via finite differences"""
    # Base value
    paths_base = generate_ou_paths(S0, kappa, theta, vol, T, N_steps, 500)
    base_value, _, _, _, _ = price_swing_lsmc(paths_base, K, r, T, N_steps, swings, Q_min, Q_max, ToP_rate)
    
    # Delta
    S_up = S0 * (1 + eps)
    paths_up = generate_ou_paths(S_up, kappa, theta, vol, T, N_steps, 500)
    val_up, _, _, _, _ = price_swing_lsmc(paths_up, K, r, T, N_steps, swings, Q_min, Q_max, ToP_rate)
    delta = (val_up - base_value) / (eps * S0)
    
    # Vega
    vol_up = vol * (1 + eps)
    paths_vega = generate_ou_paths(S0, kappa, theta, vol_up, T, N_steps, 500)
    val_vega, _, _, _, _ = price_swing_lsmc(paths_vega, K, r, T, N_steps, swings, Q_min, Q_max, ToP_rate)
    vega = (val_vega - base_value) / (eps * vol)
    
    return base_value, delta, vega

# --------------------------------------------------------------
# SIMULATION
# --------------------------------------------------------------
if run_button:
    start_time = time.time()
    
    T = T_months
    if T <= 0:
        T = 1/12
    
    with st.spinner("🔮 Running simulation..."):

        paths = generate_ou_paths(S0, kappa, theta, vol, T, N_steps, N_paths)
        
        value, std_error, Q_opt, payoff_final, total_vol_used = price_swing_lsmc(
            paths, K, r, T, N_steps, swings, Q_min_pct, Q_max_pct, ToP_rate
        )
        
        _, delta, vega = compute_greeks(
            S0, K, r, T, N_steps, swings, Q_min_pct, Q_max_pct, ToP_rate, vol, kappa, theta
        )
    
    elapsed = time.time() - start_time
    
    # ----------------------------------------------------------
    # RESULTS
    # ----------------------------------------------------------
    st.markdown("---")
    st.markdown("### 📊 Valuation Results")
    
    col_a, col_b, col_c, col_d, col_e = st.columns(5)
    
    with col_a:
        st.metric("💰 Fair Value", f"{value:.4f} M$", delta=f"±{std_error:.4f}")
    with col_b:
        st.metric("📉 Delta", f"{delta:.4f}")
    with col_c:
        st.metric("📈 Vega", f"{vega:.4f}")
    with col_d:
        prob_penalty = np.mean(total_vol_used < Q_min_pct)
        st.metric("⚠️ ToP Probability", f"{prob_penalty*100:.1f}%")
    with col_e:
        st.metric("⚡ Time", f"{elapsed:.2f}s")
    
    # ----------------------------------------------------------
    # CHART 1 - Price paths
    # ----------------------------------------------------------
    st.markdown("---")
    st.markdown("### 📈 Gas Price Simulation")
    
    fig1, ax1 = plt.subplots(figsize=(14, 5))
    time_grid = np.linspace(0, T*12, N_steps+1)
    
    for i in range(min(50, N_paths)):
        ax1.plot(time_grid, paths[i, :], lw=0.5, alpha=0.4, color='#1a4a6f')
    
    ax1.axhline(K, color='#f5a623', linestyle='--', linewidth=2, label=f'Strike K = {K}$')
    ax1.axhline(theta, color='#10b981', linestyle=':', linewidth=1.5, label=f'Mean θ = {theta}$')
    ax1.set_xlabel("Time (months)")
    ax1.set_ylabel("Gas Price ($/MMBtu)")
    ax1.set_title("Simulated price paths - Ornstein-Uhlenbeck model")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    st.pyplot(fig1)
    
    # ----------------------------------------------------------
    # CHART 2 - Exercise heatmap
    # ----------------------------------------------------------
    st.markdown("### 🎯 Swing Exercise Decisions")
    st.caption("Green = swing exercised (120% volume), Red = no exercise (80% volume)")
    
    exercise_matrix = (Q_opt[:min(30, N_paths), :] > (Q_min_pct * (1.0/N_steps))).astype(int)
    
    fig2, ax2 = plt.subplots(figsize=(14, 5))
    sns.heatmap(exercise_matrix, cmap="RdYlGn", cbar_kws={'label': 'Swing exercised'}, ax=ax2)
    ax2.set_xlabel("Time steps")
    ax2.set_ylabel("Simulation paths")
    ax2.set_title("Exercise heatmap (first 30 paths)")
    st.pyplot(fig2)
    
    # ----------------------------------------------------------
    # CHART 3 - Payoff distribution
    # ----------------------------------------------------------
    st.markdown("### 📊 Net Payoff Distribution")
    
    fig3, ax3 = plt.subplots(figsize=(10, 5))
    sns.histplot(payoff_final, bins=40, kde=True, ax=ax3, color='#1a4a6f', alpha=0.7)
    ax3.axvline(value, color='#f5a623', linestyle='--', linewidth=2, label=f'Mean = {value:.3f} M$')
    ax3.set_xlabel("Net Payoff (M$)")
    ax3.set_ylabel("Frequency")
    ax3.set_title("Payoff distribution after Take-or-Pay penalty")
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    st.pyplot(fig3)
    
    # ----------------------------------------------------------
    # STATISTICS
    # ----------------------------------------------------------
    col_stats, col_contract = st.columns(2)
    
    with col_stats:
        st.markdown("### 📦 Statistics")
        stats_data = {
            "Metric": ["Mean", "Median", "Std Dev", "VaR 5%", "VaR 95%"],
            "Value (M$)": [
                f"{np.mean(payoff_final):.4f}",
                f"{np.median(payoff_final):.4f}",
                f"{np.std(payoff_final):.4f}",
                f"{np.percentile(payoff_final, 5):.4f}",
                f"{np.percentile(payoff_final, 95):.4f}"
            ]
        }
        st.dataframe(pd.DataFrame(stats_data), use_container_width=True, hide_index=True)
    
    with col_contract:
        st.markdown("### 📋 Contract Summary")
        contract_data = {
            "Parameter": ["Swings", "Q_min", "Q_max", "ToP rate", "Strike"],
            "Value": [f"{swings}", f"{Q_min_pct*100:.0f}%", f"{Q_max_pct*100:.0f}%", f"{ToP_rate*100:.0f}%", f"{K}$"]
        }
        st.dataframe(pd.DataFrame(contract_data), use_container_width=True, hide_index=True)
    
    # ----------------------------------------------------------
    # SCENARIOS
    # ----------------------------------------------------------
    st.markdown("---")
    st.markdown("### 🌡️ Risk Analysis - Scenarios")
    
    col_s1, col_s2, col_s3 = st.columns(3)
    
    with col_s1:
        st.markdown("""
        <div class="scenario-card">
            <h4 style="color: #1a4a6f;">❄️ Cold winter</h4>
            <p style="color: #1e293b;">Price: 4.50$ | Demand: High</p>
            <p style="color: #1e293b;">Volume: 120%</p>
            <span class="risk-badge risk-low">Effective protection</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s2:
        st.markdown("""
        <div class="scenario-card">
            <h4 style="color: #1a4a6f;">🌡️ Normal winter</h4>
            <p style="color: #1e293b;">Price: 3.20$ | Demand: Normal</p>
            <p style="color: #1e293b;">Volume: 90-110%</p>
            <span class="risk-badge risk-medium">Moderate coverage</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s3:
        st.markdown("""
        <div class="scenario-card">
            <h4 style="color: #1a4a6f;">☀️ Mild winter</h4>
            <p style="color: #1e293b;">Price: 2.50$ | Demand: Low</p>
            <p style="color: #1e293b;">Volume: 80%</p>
            <span class="risk-badge risk-high">Possible penalty</span>
        </div>
        """, unsafe_allow_html=True)
    
    # ----------------------------------------------------------
    # SENSITIVITY
    # ----------------------------------------------------------
    st.markdown("### 🔁 Sensitivity to κ (mean-reversion)")
    
    kappa_values = [0.1, 0.3, 0.5, 0.8, 1.0, 1.5, 2.0]
    values_kappa = []
    
    for k in kappa_values:
        paths_k = generate_ou_paths(S0, k, theta, vol, T, min(30, N_steps), min(300, N_paths))
        val_k, _, _, _, _ = price_swing_lsmc(paths_k, K, r, T, min(30, N_steps), swings, Q_min_pct, Q_max_pct, ToP_rate)
        values_kappa.append(val_k)
    
    fig4, ax4 = plt.subplots(figsize=(12, 5))
    ax4.plot(kappa_values, values_kappa, marker='o', linewidth=2, markersize=8, color='#f5a623')
    ax4.fill_between(kappa_values, values_kappa, alpha=0.2, color='#f5a623')
    ax4.set_xlabel("κ (mean-reversion strength)")
    ax4.set_ylabel("Option value (M$)")
    ax4.set_title("Impact of mean-reversion on the premium")
    ax4.axvline(kappa, color='#1a4a6f', linestyle='--', linewidth=1.5, label=f'Current κ = {kappa}')
    ax4.grid(True, alpha=0.3)
    ax4.legend()
    st.pyplot(fig4)
    
    # ----------------------------------------------------------
    # CONCLUSION
    # ----------------------------------------------------------
    st.markdown(f"""
    <div class="footer">
        <h3 style="margin: 0; color: white;">✅ Zeki's Final Recommendation</h3>
        <p style="margin: 0.5rem 0; color: white;">Premium = {value:.4f} M$ | Penalty probability = {prob_penalty*100:.1f}%</p>
        <p style="font-size: 0.8rem; margin-top: 0.5rem; color: white;">📅 LSMC Simulation | Ornstein-Uhlenbeck Model</p>
    </div>
    """, unsafe_allow_html=True)
    
else:
    st.info("👈 Configure the parameters above and click 'Run simulation'")