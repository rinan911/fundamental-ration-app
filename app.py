import streamlit as st

# --------- PAGE CONFIG ---------
st.set_page_config(
    page_title="Fundamental Ratio Calculator",
    page_icon="📊",
    layout="wide",
)

st.markdown("<h2 style='text-align:center;'>📊 Fundamental Ratio Calculator</h2>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:gray;'>Enter numbers from the annual report. All values in the same unit (₹ crore, ₹ lakh, etc.).</p>",
    unsafe_allow_html=True,
)

st.markdown("---")

# --------- INPUTS LAYOUT ---------
# Use 3 columns for cleaner layout
col_market, col_pl, col_bs = st.columns(3)

# ---------- Market Data ----------
with col_market:
    st.subheader("Market Data")
    market_price = st.number_input("Market price per share", min_value=0.0, value=0.0)
    market_cap = st.number_input("Market cap", min_value=0.0, value=0.0)

# ---------- Income Statement ----------
with col_pl:
    st.subheader("Income Statement")
    revenue = st.number_input("Revenue from operations", min_value=0.0, value=0.0)
    other_income = st.number_input("Other income", min_value=0.0, value=0.0)
    total_income = st.number_input("Total income", min_value=0.0, value=0.0)

    st.markdown("**Expenses & Profit**")
    finance_cost = st.number_input("Finance cost", min_value=0.0, value=0.0)
    dep_amort = st.number_input("D&A (Depreciation & amortization)", min_value=0.0, value=0.0)
    total_expense = st.number_input("Total expense", min_value=0.0, value=0.0)
    pbt = st.number_input("PBT", min_value=0.0, value=0.0)
    tax = st.number_input("Tax", min_value=0.0, value=0.0)
    pat = st.number_input("PAT (Net profit)", min_value=0.0, value=0.0)

    ebit_reported = st.number_input("EBIT (if reported)", min_value=0.0, value=0.0)
    ebitda_reported = st.number_input("EBITDA (if reported)", min_value=0.0, value=0.0)

# ---------- Balance Sheet ----------
with col_bs:
    st.subheader("Balance Sheet")
    equity = st.number_input("Equity (Shareholders' funds)", min_value=0.0, value=0.0)
    total_assets = st.number_input("Total assets", min_value=0.0, value=0.0)
    total_liabilities = st.number_input("Total liabilities", min_value=0.0, value=0.0)
    current_liabilities = st.number_input("Current liabilities", min_value=0.0, value=0.0)

    outstanding_shares = st.number_input("Outstanding shares", min_value=0.0, value=0.0)

    cash_eq = st.number_input("Cash & equivalents", min_value=0.0, value=0.0)
    total_debt = st.number_input("Total debt", min_value=0.0, value=0.0)
    net_debt = st.number_input("Net debt", min_value=0.0, value=0.0)

st.markdown("---")

def div(a, b):
    if b == 0 or b is None:
        return None
    return a / b

# --------- CALCULATE BUTTON ---------
center_col = st.columns(3)[1]
with center_col:
    calculate = st.button("📌 Calculate Ratios", use_container_width=True)

if calculate:
    # EBIT & EBITDA (auto-calc if possible)
    ebit = ebit_reported if ebit_reported > 0 else (pbt + finance_cost if pbt > 0 else None)
    ebitda = ebitda_reported if ebitda_reported > 0 else (ebit + dep_amort if ebit is not None else None)

    # Ratios
    eps = div(pat, outstanding_shares)
    bv = div(equity, outstanding_shares)
    pe = div(market_price, eps) if market_price > 0 else None
    pb = div(market_price, bv) if market_price > 0 else None
    de = div(total_debt, equity)
    roe = div(pat, equity)
    if roe is not None:
        roe *= 100
    capital_employed = equity + total_debt
    roce = div(ebit, capital_employed)
    if roce is not None:
        roce *= 100
    ev = market_cap + net_debt if net_debt > 0 else market_cap + total_debt - cash_eq
    ev_ebitda = div(ev, ebitda)

    # --------- PRETTY RESULTS ---------
    st.markdown("## ⭐ Key Ratios")

    # Row 1
    r1c1, r1c2, r1c3, r1c4 = st.columns(4)
    # Row 2
    r2c1, r2c2, r2c3, r2c4 = st.columns(4)

    def metric_box(col, label, value, suffix=""):
        with col:
            if value is None:
                st.metric(label, value="—")
            else:
                if isinstance(value, float):
                    st.metric(label, f"{value:.2f}{suffix}")
                else:
                    st.metric(label, f"{value}{suffix}")

    # First row metrics
    metric_box(r1c1, "EPS", eps)
    metric_box(r1c2, "Book Value (BV)", bv)
    metric_box(r1c3, "P/E", pe)
    metric_box(r1c4, "P/B", pb)

    # Second row metrics
    metric_box(r2c1, "D/E", de)
    metric_box(r2c2, "ROE (%)", roe, "%")
    metric_box(r2c3, "ROCE (%)", roce, "%")
    metric_box(r2c4, "EV/EBITDA", ev_ebitda)

    # Internal details in expander
    with st.expander("🔍 Internal calculated values (for checking)"):
        st.write(f"**EBIT:** {ebit if ebit is not None else '—'}")
        st.write(f"**EBITDA:** {ebitda if ebitda is not None else '—'}")
        st.write(f"**Enterprise Value (EV):** {ev if ev is not None else '—'}")

    st.caption("Tip: Keep all rupee values in the same unit (all in ₹ crore, or all in ₹).")
