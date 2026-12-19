import streamlit as st
import pandas as pd

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Loan & Credit Risk Calculator",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# ==========================================================

# 2. CUSTOM CSS – IMPROVED TEXT CLARITY AND CONTRAST

# ==========================================================

st.markdown("""

\<style>      /\* =========================================        MAIN APPLICATION     ========================================= \*/      .stApp {         background-color: #f3f7fc;         color: #1f2937;     }      .block-container {         padding-top: 1.8rem;         padding-bottom: 3rem;         max-width: 1450px;     }      /\* =========================================        HEADINGS     ========================================= \*/      h1, h2, h3, h4, h5, h6 {         color: #12345b !important;         font-weight: 700 !important;     }      /\* Main body text \*/     p, li, span {         color: #26364a;     }      /\* Captions and descriptions \*/     .stCaption,     [data-testid="stCaptionContainer"] p {         color: #526174 !important;         font-size: 14px !important;     }      /\* =========================================        METRIC CARDS     ========================================= \*/      div[data-testid="stMetric"] {         background: linear-gradient(135deg, #ffffff, #f8fbff);         border: 1px solid #dce7f5;         border-radius: 15px;         padding: 20px 22px;         box-shadow: 0 3px 10px rgba(24, 59, 100, 0.05);     }      div[data-testid="stMetricLabel"] {         color: #344b65 !important;         font-weight: 650 !important;     }      div[data-testid="stMetricValue"] {         color: #1456a0 !important;         font-weight: 750 !important;     }      div[data-testid="stMetricDelta"] {         color: #344b65 !important;     }      /\* =========================================        DASHBOARD HEADER     ========================================= \*/      .hero {         background: linear-gradient(120deg, #12345b, #1768ac);         padding: 30px;         border-radius: 18px;         color: #ffffff !important;         margin-bottom: 25px;     }      .hero h1 {         color: #ffffff !important;         margin-bottom: 8px;     }      .hero p {         color: #ffffff !important;         font-size: 16px;         margin-bottom: 0;     }      /\* =========================================        SIDEBAR     ========================================= \*/      section[data-testid="stSidebar"] {         background-color: #eaf1fa;     }      section[data-testid="stSidebar"] h1,     section[data-testid="stSidebar"] h2,     section[data-testid="stSidebar"] h3 {         color: #12345b !important;     }      section[data-testid="stSidebar"] p,     section[data-testid="stSidebar"] span,     section[data-testid="stSidebar"] label {         color: #263b55 !important;     }      /\* Sidebar radio buttons \*/     section[data-testid="stSidebar"] div[role="radiogroup"] label {         color: #1f3652 !important;         font-weight: 600 !important;     }      /\* =========================================        INPUT FIELDS     ========================================= \*/      label,     [data-testid="stWidgetLabel"] p {         color: #263b55 !important;         font-weight: 650 !important;     }      input,     textarea {         color: #172b4d !important;         background-color: #ffffff !important;     }      input::placeholder,     textarea::placeholder {         color: #718096 !important;         opacity: 1;     }      /\* Select boxes \*/     div[data-baseweb="select"] \* {         color: #263b55 !important;     }      /\* Number input buttons \*/     div[data-testid="stNumberInput"] button {         color: #1456a0 !important;     }      /\* =========================================        DATAFRAMES / TABLES     ========================================= \*/      [data-testid="stDataFrame"] {         border: 1px solid #dce7f5;         border-radius: 10px;     }      /\* =========================================        STATUS MESSAGES     ========================================= \*/      .status {         padding: 12px 16px;         border-radius: 10px;         margin: 8px 0;         font-weight: 600;     }      .status-good {         background-color: #e5f6ed;         color: #145c3a !important;         border-left: 5px solid #239b62;     }      .status-warning {         background-color: #fff4d6;         color: #704900 !important;         border-left: 5px solid #e5a000;     }      .status-danger {         background-color: #fde8e7;         color: #922323 !important;         border-left: 5px solid #d64545;     }      .status-info {         background-color: #e8f2ff;         color: #174579 !important;         border-left: 5px solid #2878c8;     }      /\* =========================================        ALERTS AND INFORMATION BOXES     ========================================= \*/      [data-testid="stAlert"] p {         color: #263b55 !important;     }      /\* =========================================        DIVIDERS     ========================================= \*/      hr {         border-color: #cbd8e8 !important;     }      /\* =========================================        BUTTONS     ========================================= \*/      .stButton button {         font-weight: 650 !important;     }      /\* =========================================        FOOTER     ========================================= \*/      .footer {         text-align: center;         color: #526174 !important;         font-size: 13px;         padding-top: 25px;     }  \</style>

""", unsafe_allow_html=True)



# ==========================================================
# 3. HELPER FUNCTIONS
# ==========================================================

def format_lkr(value):
    """Format an amount in Sri Lankan rupees."""
    return f"LKR {value:,.2f}"


def status_message(message, status="info"):
    """Display a styled status message."""
    st.markdown(
        f'<div class="status status-{status}">{message}</div>',
        unsafe_allow_html=True
    )


# ==========================================================
# 4. SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("## 🏦 Loan Assessment")

    st.caption("Credit Risk Analysis Dashboard")

    st.divider()

    st.markdown("### 📌 Navigation")

    section = st.radio(
        "Select a section",
        [
            "Loan Overview",
            "DSCR Analysis",
            "Collateral Analysis",
            "Repayment Schedule"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### ℹ️ Calculation Notes")

    st.caption(
        "Loan repayment assumes a reducing-balance loan "
        "with equal monthly installments."
    )

    st.caption(
        "DSCR uses the net profit and total finance cost "
        "entered by the user."
    )

    st.caption(
        "All figures are indicative and should be verified "
        "against the institution's approved credit methodology."
    )

    st.divider()

    if st.button("🔄 Reset All Inputs", use_container_width=True):
        st.session_state.clear()
        st.rerun()


# ==========================================================
# 5. DASHBOARD HEADER
# ==========================================================

st.markdown("""
<div class="hero">
    <h1>🏦 Loan & Credit Risk Calculator</h1>
    <p>
        Monthly Installment Analysis |
        Debt Service Coverage Ratio |
        Collateral Coverage Assessment
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================================
# 6. LOAN DETAILS
# ==========================================================

st.markdown("## 📝 Loan Details")

st.caption(
    "Enter the proposed loan details to calculate repayment "
    "obligations and assess the facility."
)

loan_col1, loan_col2, loan_col3 = st.columns(3)

with loan_col1:
    loan_amount = st.number_input(
        "Loan Amount (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f",
        help="Enter the proposed loan facility amount."
    )

with loan_col2:
    loan_term = st.number_input(
        "Loan Term (Months)",
        min_value=0,
        value=0,
        step=1,
        help="Enter the total repayment period in months."
    )

with loan_col3:
    annual_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=0.0,
        step=0.25,
        format="%.2f",
        help="Enter the annual interest rate."
    )


# ==========================================================
# 7. INCOME AND DSCR INPUTS
# ==========================================================

st.divider()

st.markdown("## 💰 Income & DSCR Analysis")

st.caption(
    "Enter the applicant's net profit and total finance cost "
    "according to your approved credit assessment methodology."
)

income_col1, income_col2 = st.columns(2)

with income_col1:
    net_profit = st.number_input(
        "Net Profit (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f",
        help="Enter net profit for the period used in the assessment."
    )

with income_col2:
    total_finance_cost = st.number_input(
        "Total Finance Cost (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f",
        help=(
            "Enter the total finance cost for the same period "
            "as net profit, using the applicable credit methodology."
        )
    )


# ==========================================================
# 8. COLLATERAL DETAILS
# ==========================================================

st.divider()

st.markdown("## 🏠 Property Valuation Details")

st.caption(
    "Enter the collateral valuation figures to assess "
    "the proposed exposure against the property's values."
)

property_col1, property_col2 = st.columns(2)

with property_col1:
    market_value = st.number_input(
        "Market Value (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f",
        help="Enter the property's market value."
    )

with property_col2:
    fsv = st.number_input(
        "Forced Sale Value - FSV (LKR)",
        min_value=0.0,
        value=0.0,
        step=100000.0,
        format="%.2f",
        help="Enter the property's forced sale value."
    )


# ==========================================================
# 9. LOAN REPAYMENT CALCULATIONS
# ==========================================================

monthly_rate = annual_rate / 100 / 12

if loan_amount <= 0 or loan_term <= 0:

    emi = 0.0
    total_repayment = 0.0
    total_interest = 0.0

elif monthly_rate == 0:

    emi = loan_amount / loan_term
    total_repayment = emi * loan_term
    total_interest = 0.0

else:

    factor = (1 + monthly_rate) ** (-loan_term)

    emi = loan_amount * monthly_rate / (1 - factor)

    total_repayment = emi * loan_term

    total_interest = total_repayment - loan_amount


# ==========================================================
# 10. DSCR CALCULATION
# ==========================================================

if total_finance_cost > 0:

    dscr = net_profit / total_finance_cost

else:

    dscr = None


# ==========================================================
# 11. COLLATERAL RATIO CALCULATIONS
# ==========================================================

ltv = (
    loan_amount / market_value * 100
    if market_value > 0
    else None
)

fsv_exposure = (
    loan_amount / fsv * 100
    if fsv > 0
    else None
)

fsv_surplus = fsv - loan_amount


# ==========================================================
# 12. LOAN OVERVIEW
# ==========================================================

if section == "Loan Overview":

    st.markdown("## 📊 Loan Calculation Results")

    st.caption(
        "Summary of the proposed facility and estimated "
        "repayment obligations."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Monthly Installment",
            format_lkr(emi)
        )

    with col2:
        st.metric(
            "Total Interest Payable",
            format_lkr(total_interest)
        )

    with col3:
        st.metric(
            "Total Repayment",
            format_lkr(total_repayment)
        )

    st.divider()

    st.markdown("### 📋 Facility Summary")

    summary = pd.DataFrame({
        "Particulars": [
            "Loan Amount",
            "Annual Interest Rate",
            "Loan Term",
            "Monthly Installment",
            "Total Interest Payable",
            "Total Repayment"
        ],
        "Value": [
            format_lkr(loan_amount),
            f"{annual_rate:.2f}%",
            f"{loan_term} months",
            format_lkr(emi),
            format_lkr(total_interest),
            format_lkr(total_repayment)
        ]
    })

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### 💡 Key Observations")

    if loan_amount <= 0:

        status_message(
            "Enter a loan amount greater than zero to begin the analysis.",
            "info"
        )

    elif loan_term <= 0:

        status_message(
            "Enter a loan term greater than zero to calculate installments.",
            "warning"
        )

    else:

        status_message(
            f"Estimated monthly installment: {format_lkr(emi)}",
            "info"
        )

        if total_interest > 0:

            interest_ratio = total_interest / loan_amount * 100

            st.write(
                f"Total interest represents approximately "
                f"**{interest_ratio:.2f}%** of the original loan amount "
                "over the full loan term."
            )

        else:

            st.write(
                "No interest is charged under the current inputs."
            )


# ==========================================================
# 13. DSCR ANALYSIS
# ==========================================================

elif section == "DSCR Analysis":

    st.markdown("## 💰 Debt Service Coverage Analysis")

    st.caption(
        "DSCR is calculated using the formula specified "
        "for this application."
    )

    st.latex(
        r"\text{DSCR} = "
        r"\frac{\text{Net Profit}}{\text{Total Finance Cost}}"
    )

    st.divider()

    dscr_col1, dscr_col2, dscr_col3 = st.columns(3)

    with dscr_col1:

        st.metric(
            "Net Profit",
            format_lkr(net_profit)
        )

    with dscr_col2:

        st.metric(
            "Total Finance Cost",
            format_lkr(total_finance_cost)
        )

    with dscr_col3:

        st.metric(
            "DSCR",
            f"{dscr:.2f}x" if dscr is not None else "N/A"
        )

    st.divider()

    st.markdown("### 📈 DSCR Interpretation")

    if total_finance_cost <= 0:

        status_message(
            "DSCR cannot be calculated because total finance cost "
            "must be greater than zero.",
            "warning"
        )

    elif dscr < 1:

        status_message(
            "DSCR is below 1.00x. Net profit is insufficient "
            "to cover the entered total finance cost.",
            "danger"
        )

    elif dscr < 1.25:

        status_message(
            "DSCR is between 1.00x and 1.25x. Although net profit "
            "exceeds the entered finance cost, the coverage margin "
            "is relatively limited.",
            "warning"
        )

    else:

        status_message(
            "DSCR is 1.25x or above. Net profit exceeds the "
            "entered finance cost with a larger coverage margin. "
            "This alone does not establish creditworthiness.",
            "good"
        )

    st.info(
        "The 1.00x and 1.25x levels are illustrative interpretation "
        "bands, not universal lending approval criteria. Apply "
        "your institution's approved thresholds."
    )

    if dscr is not None:

        st.markdown("### 🔎 Additional Information")

        if dscr >= 1:

            surplus = net_profit - total_finance_cost

            st.write(
                f"Net profit exceeds the entered finance cost by "
                f"**{format_lkr(surplus)}** for the period assessed."
            )

        else:

            shortfall = total_finance_cost - net_profit

            st.write(
                f"Net profit is below the entered finance cost by "
                f"**{format_lkr(shortfall)}** for the period assessed."
            )

        st.caption(
            "Ensure net profit and total finance cost relate to "
            "the same reporting period. If the approved DSCR "
            "methodology includes principal repayments or other "
            "debt service obligations, incorporate those as required."
        )


# ==========================================================
# 14. COLLATERAL ANALYSIS
# ==========================================================

elif section == "Collateral Analysis":

    st.markdown("## 🏠 Collateral Coverage Analysis")

    st.caption(
        "Assess the proposed loan exposure against market value "
        "and forced sale value."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Loan-to-Value (LTV)",
            f"{ltv:.2f}%" if ltv is not None else "N/A"
        )

        if ltv is not None:

            st.write("Exposure compared with market value")

            st.progress(min(ltv / 100, 1.0))

            if ltv > 100:

                status_message(
                    "Loan amount exceeds the property's market value.",
                    "danger"
                )

            elif ltv > 80:

                status_message(
                    "LTV is above 80%. Review the applicable "
                    "lending limits and collateral requirements.",
                    "warning"
                )

            else:

                status_message(
                    "Loan amount is within the property's market value.",
                    "good"
                )

    with col2:

        st.metric(
            "Exposure Against FSV",
            f"{fsv_exposure:.2f}%"
            if fsv_exposure is not None
            else "N/A"
        )

        if fsv_exposure is not None:

            st.write("Exposure compared with forced sale value")

            st.progress(min(fsv_exposure / 100, 1.0))

            if fsv_exposure > 100:

                status_message(
                    "Loan amount exceeds the forced sale value. "
                    "The collateral value alone does not cover "
                    "the proposed exposure.",
                    "danger"
                )

            elif fsv_exposure > 80:

                status_message(
                    "Exposure is above 80% of FSV. Review "
                    "the applicable collateral coverage requirements.",
                    "warning"
                )

            else:

                status_message(
                    "Loan amount is within the forced sale value.",
                    "good"
                )

    st.divider()

    st.markdown("### 📊 Valuation Comparison")

    valuation_summary = pd.DataFrame({
        "Valuation Particulars": [
            "Proposed Loan Amount",
            "Market Value",
            "Forced Sale Value",
            "FSV Less Proposed Loan"
        ],
        "Amount (LKR)": [
            loan_amount,
            market_value,
            fsv,
            fsv_surplus
        ]
    })

    st.dataframe(
        valuation_summary,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Amount (LKR)": st.column_config.NumberColumn(
                format="LKR %.2f"
            )
        }
    )

    st.caption(
        "This analysis compares the proposed loan with the entered "
        "property values. It does not establish the property's "
        "legally enforceable security value or account for existing "
        "mortgages, prior-ranking charges, accrued interest, "
        "realisation costs or other secured liabilities."
    )


# ==========================================================
# 15. REPAYMENT ANALYSIS
# ==========================================================

elif section == "Repayment Schedule":

    st.markdown("## 📅 Repayment Analysis")

    st.caption(
        "Review the estimated repayment composition "
        "for the proposed loan."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Principal Amount",
            format_lkr(loan_amount)
        )

    with col2:

        st.metric(
            "Total Interest",
            format_lkr(total_interest)
        )

    st.divider()

    st.markdown("### 📊 Principal vs Interest")

    if loan_amount > 0 and loan_term > 0:

        repayment_data = pd.DataFrame({
            "Component": [
                "Loan Principal",
                "Total Interest"
            ],
            "Amount (LKR)": [
                loan_amount,
                total_interest
            ]
        })

        st.bar_chart(
            repayment_data.set_index("Component"),
            horizontal=True
        )

        st.markdown("### 🧾 Repayment Summary")

        st.write(
            f"**Loan amount:** {format_lkr(loan_amount)}"
        )

        st.write(
            f"**Total interest:** {format_lkr(total_interest)}"
        )

        st.write(
            f"**Total repayment:** {format_lkr(total_repayment)}"
        )

        st.write(
            f"**Loan tenure:** {loan_term} months"
        )

        st.write(
            f"**Monthly installment:** {format_lkr(emi)}"
        )

    else:

        status_message(
            "Enter a positive loan amount and a loan term greater "
            "than zero to view the repayment analysis.",
            "info"
        )

    st.caption(
        "This is a repayment summary, not a contractual amortisation "
        "schedule. Actual payments may differ due to fees, insurance, "
        "rounding, payment dates, rate changes or other loan terms."
    )


# ==========================================================
# 16. FOOTER
# ==========================================================

st.divider()

st.markdown("""
<div class="footer">
    Loan & Credit Risk Calculator |
    For indicative credit assessment purposes
    <br>
    All calculations should be verified before making lending decisions.
</div>
""", unsafe_allow_html=True)


# & "C:\Users\3086\AppData\Local\Python\pythoncore-3.14-64\python.exe" -m streamlit run "C:\Thisuri-20260806T090838Z-1-001\Thisuri\Loan files\loan_calculator.py"
