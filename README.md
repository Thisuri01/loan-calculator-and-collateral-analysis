# Loan Calculator & Collateral Analysis

A Python-based interactive web application built using **Streamlit** to calculate monthly loan instalments and analyse collateral coverage. The application provides key financial indicators to support loan assessment and credit risk analysis.

## Overview

This application allows users to enter loan details and property valuation information to calculate loan repayment obligations and assess collateral coverage.

It provides an interactive interface with real-time calculations and visual indicators.

## Features

### 1. Loan Repayment Analysis
- Input loan amount (LKR).
- Specify loan term in months.
- Enter annual interest rate.
- Calculate monthly loan instalments (EMI).
- Calculate total interest payable.
- Calculate total loan repayment.

### 2. Collateral Coverage Analysis
- Input property market value.
- Input Forced Sale Value (FSV).
- Calculate Loan-to-Value (LTV) ratio.
- Calculate loan exposure as a percentage of FSV.

### 3. Interactive Dashboard
- User-friendly Streamlit interface.
- Real-time financial calculations.
- Visual collateral coverage indicators.
- Financial results displayed using interactive metric cards.

## Financial Calculations

The application uses the following formulas:

### 1. Monthly Interest Rate

$$
r = \frac{\text{Annual Interest Rate}}{12 \times 100}
$$

### 2. Monthly Instalment (EMI)

$$
EMI = \frac{P \times r}{1-(1+r)^{-n}}
$$

Where:

- $P$ = Loan amount
- $r$ = Monthly interest rate
- $n$ = Loan term in months

### 3. Total Repayment

$$
\text{Total Repayment} = EMI \times n
$$

### 4. Total Interest Payable

$$
\text{Total Interest} = \text{Total Repayment} - P
$$

### 5. Loan-to-Value (LTV) Ratio

$$
LTV = \frac{\text{Loan Amount}}{\text{Market Value}} \times 100
$$

### 6. Exposure Against Forced Sale Value

$$
\text{FSV Exposure} = \frac{\text{Loan Amount}}{\text{Forced Sale Value}} \times 100
$$


## Technologies Used

- Python
- Streamlit

## Installation and Usage

**1. Clone the repository**

```bash
git clone https://github.com/Thisuri01/loan-calculator-and-collateral-analysis.git
```

**2. Navigate to the project directory**

```bash
cd loan-calculator-and-collateral-analysis
```

**3. Install the required library**

```bash
pip install streamlit
```

**4. Run the application**

```bash
streamlit run loan_calculator.py
```

The application will open in your default web browser.

## Application Preview

Add screenshots of the application here to demonstrate its interface and functionality.

## Potential Applications

- Preliminary loan repayment assessment.
- Collateral valuation analysis.
- Credit risk assessment support.
- Loan facility evaluation.

## Author

**Thisuri Jayarathne**

- GitHub: [@Thisuri01](https://github.com/Thisuri01)
