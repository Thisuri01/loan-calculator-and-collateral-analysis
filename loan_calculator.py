
import streamlit as st

# -------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------
st.set_page_config(
    page_title="Loan Calculator",
    page_icon="🏦",
    layout="wide"
)

# -------------------------------------------
# CUSTOM STYLING
# -------------------------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #f4f7fb;
    }

    h1, h2, h3 {
        color: #12345b;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #dce5f0;
        border-radius: 12px;
        padding: 20px;
    }

    div[data-testid="stMetricValue"] {
        color: #1456a0;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------
# TITLE
# -------------------------------------------
st.title("🏦 Loan Calculator")
st.caption("Monthly Installment & Collateral Coverage Analysis")

st.divider()

# -------------------------------------------
# LOAN INPUTS
# -------------------------------------------
st.subheader("Loan Details")

col1, col2, col3 = st.columns(3)

with col1:
    loan_amount = st.number_input(
        "Loan Amount (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f"
    )

with col2:
    loan_term = st.number_input(
        "Loan Term (Months)",
        min_value=0,
        value=0,
        step=1
    )

with col3:
    annual_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=0.0,
        step=0.25,
        format="%.2f"
    )

# -------------------------------------------
# COLLATERAL DETAILS
# -------------------------------------------
st.subheader("Property Valuation Details")

col4, col5 = st.columns(2)

with col4:
    market_value = st.number_input(
        "Market Value (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f"
    )

with col5:
    fsv = st.number_input(
        "Forced Sale Value (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f"
    )

# -------------------------------------------
# MONTHLY INSTALLMENT CALCULATION
# -------------------------------------------
monthly_rate = annual_rate / 100 / 12

if loan_amount == 0 or loan_term == 0:
    emi = 0.0
elif monthly_rate == 0:
    emi = loan_amount / loan_term
else:
    factor = (1 + monthly_rate) ** (-loan_term)
    emi = loan_amount * monthly_rate / (1 - factor)

total_repayment = emi * loan_term
total_interest = total_repayment - loan_amount

# -------------------------------------------
# COLLATERAL RATIOS
# -------------------------------------------
ltv = (
    loan_amount / market_value * 100
    if market_value > 0 else None
)

fsv_exposure = (
    loan_amount / fsv * 100
    if fsv > 0 else None
)

# -------------------------------------------
# DISPLAY RESULTS
# -------------------------------------------
st.divider()
st.subheader("Loan Calculation Results")

col6, col7, col8 = st.columns(3)

with col6:
    st.metric(
        "Monthly Installment",
        f"LKR {emi:,.2f}"
    )

with col7:
    st.metric(
        "Total Interest Payable",
        f"LKR {total_interest:,.2f}"
    )

with col8:
    st.metric(
        "Total Repayment",
        f"LKR {total_repayment:,.2f}"
    )

st.divider()

st.subheader("Collateral Coverage Analysis")

col9, col10 = st.columns(2)

with col9:
    st.metric(
        "LTV Against Market Value",
        f"{ltv:.2f}%" if ltv is not None else "N/A"
    )

with col10:
    st.metric(
        "Exposure as % of FSV",
        f"{fsv_exposure:.2f}%"
        if fsv_exposure is not None else "N/A"
    )

# -------------------------------------------
# COLLATERAL VISUALIZATION
# -------------------------------------------
st.subheader("Collateral Coverage")

if ltv is not None:
    st.write(f"LTV Against MV: {ltv:.2f}%")
    st.progress(min(ltv / 100, 1.0))

if fsv_exposure is not None:
    st.write(f"Exposure Against FSV: {fsv_exposure:.2f}%")
    st.progress(min(fsv_exposure / 100, 1.0))
