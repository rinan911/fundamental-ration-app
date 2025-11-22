import streamlit as st

# --------- PAGE CONFIG ---------
st.set_page_config(
    page_title="Fundamental Ratio Calculator",
    page_icon="📊",
    layout="wide",
)

st.markdown("<h2 style='text-align:center;'>📊 Fundamental Ratio Calculator</h2>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:gray;'>Enter numbers from the annual report. Keep all ₹ values in the same unit (₹ crore, ₹ lakh, etc.).</p>",
    unsafe_allow_html=True,
)

st.markdown("---")

# --------- SECTOR SELECTION ---------
st.subheader("1️⃣ Choose Sector")

SECTOR_RULES = {
    "Auto": {
        "pe": (15.0, 25.0),
        "pb": (2.0, 5.0),
        "de": (0.0, 0.8),
        "roe": (14.0, 20.0),
        "roce": (14.0, 20.0),
        "ev_ebitda": (8.0, 14.0),
    },
    "Banking / Finance": {
        "pe": (10.0, 18.0),
        "pb": (1.2, 3.0),
        "de": None,
        "roe": (13.0, 18.0),
        "roce": None,
        "ev_ebitda": None,
    },
    "FMCG": {
        "pe": (35.0, 55.0),
        "pb": (8.0, 18.0),
        "de": (0.0, 0.5),
        "roe": (18.0, 25.0),
        "roce": (18.0, 25.0),
        "ev_ebitda": (20.0, 30.0),
    },
    "Pharma": {
        "pe": (18.0, 30.0),
        "pb": (2.5, 6.0),
        "de": (0.0, 0.7),
        "roe": (13.0, 20.0),
        "roce": (13.0, 20.0),
        "ev_ebitda": (12.0, 20.0),
    },
    "IT / Tech": {
        "pe": (20.0, 35.0),
        "pb": (3.0, 9.0),
        "de": (0.0, 0.5),
        "roe": (15.0, 22.0),
        "roce": (15.0, 22.0),
        "ev_ebitda": (14.0, 22.0),
    },
    "Steel / Metals": {
        "pe": (6.0, 12.0),
        "pb": (0.7, 2.0),
        "de": (0.0, 1.5),
        "roe": (10.0, 18.0),
        "roce": (10.0, 18.0),
        "ev_ebitda": (4.0, 8.0),
    },
    "Cement / Building Materials": {
        "pe": (18.0, 30.0),
        "pb": (2.5, 6.0),
        "de": (0.0, 0.8),
        "roe": (12.0, 18.0),
        "roce": (12.0, 18.0),
        "ev_ebitda": (10.0, 16.0),
    },
    "Other / Mixed": {
        "pe": (12.0, 25.0),
        "pb": (1.2, 4.0),
        "de": (0.0, 1.0),
        "roe": (13.0, 20.0),
        "roce": (13.0, 20.0),
        "ev_ebitda": (8.0, 14.0),
    },
}

sector = st.selectbox(
    "Select the sector of the stock you are analysing:",
    list(SECTOR_RULES.keys()),
    index=4  # default: IT / Tech
)

rules = SECTOR_RULES[sector]

st.markdown("---")

# --------- INPUTS LAYOUT ---------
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
    pat = st.number_input("PAT / Net profit", min_value=0.0, value=0.0)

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

    # --------- PRETTY METRICS ---------
    st.markdown("## ⭐ Key Ratios")

    r1c1, r1c2, r1c3, r1c4 = st.columns(4)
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

    metric_box(r1c1, "EPS", eps)
    metric_box(r1c2, "Book Value (BV)", bv)
    metric_box(r1c3, "P/E", pe)
    metric_box(r1c4, "P/B", pb)

    metric_box(r2c1, "D/E", de)
    metric_box(r2c2, "ROE (%)", roe, "%")
    metric_box(r2c3, "ROCE (%)", roce, "%")
    metric_box(r2c4, "EV/EBITDA", ev_ebitda)

    # --------- SECTOR-BASED INTERPRETATION ---------
    st.markdown("## 🔎 Sector-Based Interpretation")

    def badge(text, color):
        return f"<span style='background-color:{color}; color:white; padding:3px 8px; border-radius:10px; font-size:12px;'>{text}</span>"

    def rate_range(value, low, high, invert=False):
        if value is None or low is None or high is None:
            return None, badge("No sector rule", "#6b7280")

        if not invert:
            if value < low:
                return "good", badge("Cheap vs sector", "#22c55e")
            elif value <= high:
                return "ok", badge("Normal for sector", "#eab308")
            else:
                return "bad", badge("Expensive / stretched", "#ef4444")
        else:
            if value < low:
                return "bad", badge("Weak vs sector", "#ef4444")
            elif value <= high:
                return "ok", badge("Decent for sector", "#eab308")
            else:
                return "good", badge("Strong vs sector", "#22c55e")

    scores = {"good": 0, "ok": 0, "bad": 0}

    # P/E
    if pe is not None and rules.get("pe") is not None:
        low, high = rules["pe"]
        pe_score, pe_badge = rate_range(pe, low, high, invert=False)
        if pe_score:
            scores[pe_score] += 1
        st.markdown(f"**P/E ({pe:.2f}):** {pe_badge}", unsafe_allow_html=True)

    # P/B
    if pb is not None and rules.get("pb") is not None:
        low, high = rules["pb"]
        pb_score, pb_badge = rate_range(pb, low, high, invert=False)
        if pb_score:
            scores[pb_score] += 1
        st.markdown(f"**P/B ({pb:.2f}):** {pb_badge}", unsafe_allow_html=True)

    # D/E (if sector uses it)
    if de is not None and rules.get("de") is not None:
        low, high = rules["de"]
        de_score, de_badge = rate_range(de, low, high, invert=False)
        if de_score:
            scores[de_score] += 1
        st.markdown(f"**D/E ({de:.2f}):** {de_badge}", unsafe_allow_html=True)

    # ROE
    if roe is not None and rules.get("roe") is not None:
        low, high = rules["roe"]
        roe_score, roe_badge = rate_range(roe, low, high, invert=True)
        if roe_score:
            scores[roe_score] += 1
        st.markdown(f"**ROE ({roe:.2f}%):** {roe_badge}", unsafe_allow_html=True)

    # ROCE
    if roce is not None and rules.get("roce") is not None:
        low, high = rules["roce"]
        roce_score, roce_badge = rate_range(roce, low, high, invert=True)
        if roce_score:
            scores[roce_score] += 1
        st.markdown(f"**ROCE ({roce:.2f}%):** {roce_badge}", unsafe_allow_html=True)

    # EV/EBITDA
    if ev_ebitda is not None and rules.get("ev_ebitda") is not None:
        low, high = rules["ev_ebitda"]
        ev_score, ev_badge = rate_range(ev_ebitda, low, high, invert=False)
        if ev_score:
            scores[ev_score] += 1
        st.markdown(f"**EV/EBITDA ({ev_ebitda:.2f}):** {ev_badge}", unsafe_allow_html=True)

    # --------- OVERALL VERDICT ---------
    st.markdown("## ✅ Overall View for this Sector")

    good = scores["good"]
    ok_ = scores["ok"]
    bad = scores["bad"]

    if good >= 3 and bad == 0:
        overall_text = "Overall: 🟢 Stock looks **attractive** for this sector."
    elif bad >= 3 and good == 0:
        overall_text = "Overall: 🔴 Stock looks **risky / expensive** for this sector."
    else:
        overall_text = "Overall: 🟡 Stock looks **mixed / fairly valued** for this sector."

    st.markdown(f"**{overall_text}**")
    st.caption("This is a rule-based view tuned for India, growth tilt. Always compare with peers and multiple years.")

    with st.expander("🔍 Internal calculated values (for checking)"):
        st.write(f"**EBIT:** {ebit if ebit is not None else '—'}")
        st.write(f"**EBITDA:** {ebitda if ebitda is not None else '—'}")
        st.write(f"**Enterprise Value (EV):** {ev if ev is not None else '—'}")
