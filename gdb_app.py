import streamlit as st
from main import BankingSystem

st.set_page_config(page_title="Global Digital Bank", page_icon="🏦", layout="centered")

# Decreased font CSS for better fit on screen
st.markdown(
    """
    <style>
    html, body, [class*="css"]  {
        font-size: 16px !important;
    }
    h1, h2, h3, h4, h5, h6 {
        font-size: 1.3em !important;
        font-weight: bold !important;
    }
    label, .stRadio label, .stSidebar .stRadio label {
        font-size: 1em !important;
    }
    .stTextInput>div>input, .stNumberInput>div>input, .stSelectbox>div>div>div {
        font-size: 1em !important;
        height: 2em !important;
    }
    .stButton>button {
        font-size: 1em !important;
        padding: 0.5em 1.5em !important;
        border-radius: 6px !important;
    }
    .stMarkdown, .stSuccess, .stError, .stWarning, .stInfo {
        font-size: 1em !important;
    }
    </style>
    """, unsafe_allow_html=True
)

# Sidebar branding
with st.sidebar:
    st.image("https://img.icons8.com/color/96/bank.png", width=80)
    st.title("🏦 Global Digital Bank")
    st.markdown("---")
    st.markdown(
        """
        <div style='background-color:#2d333b; padding:10px; border-radius:10px;'>
        <span style='font-size:1.2em; color:#00BFFF; font-weight:bold;'>👤 User Profile</span><br>
        <span style='font-size:1em; color:#fafbfc;'>Name: <b>Guest User</b></span><br>
        <span style='font-size:1em; color:#fafbfc;'>Role: <b>Customer</b></span>
        </div>
        """, unsafe_allow_html=True
    )
    st.markdown("---")
    st.markdown("#### Welcome!")
    st.markdown(
        """
        <span style='font-size:1.2em; color:#00BFFF; font-weight:bold;'>
        Your secure digital banking hub.<br>
        Select a feature below to get started.
        </span>
        """, unsafe_allow_html=True
    )
    st.markdown("---")
    menu = [
        "Create Account", "Deposit", "Withdraw", "Balance Inquiry", "Close Account"
    ]
    choice = st.sidebar.radio("🔗 Main Menu", menu)
    st.markdown("---")
    st.markdown("#### 💡 Quick Tips")
    with st.expander("Show Tips"):
        st.info("""
        • Account numbers start from 1001  
        • Minimum deposit: ₹500 (Savings), ₹1000 (Current)  
        • PIN is optional but recommended for security  
        • Use the Balance Inquiry to check your funds anytime  
        """)
    st.markdown("---")
    st.markdown("#### 📞 Need Help?")
    with st.expander("Contact & Support"):
        st.markdown(
            """
            <span style='font-size:1.1em; color:#fafbfc;'>
            <b>Email:</b> support@talenciaglobal.com<br>
            <b>Phone:</b> +91-12345-67890<br>
            <b>Live Chat:</b> Available 9am–6pm
            </span>
            """, unsafe_allow_html=True
        )
    st.markdown("---")
    st.markdown("<p style='color: #888; font-size:1em;'>© 2025 Talenciaglobal</p>", unsafe_allow_html=True)

# Use session state to persist the BankingSystem object
if "bank" not in st.session_state:
    st.session_state.bank = BankingSystem()
bank = st.session_state.bank

st.markdown("<h1 style='text-align: center; color: #00BFFF;'>Global Digital Bank (GDB)</h1>", unsafe_allow_html=True)
st.markdown("---")

if choice == "Create Account":
    st.header("📝 Create Account")
    col1, col2, col3 = st.columns([2,2,1])
    with col1:
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=18, step=1)
    with col2:
        account_type = st.selectbox("Account Type", ["Savings", "Current"])
        initial_deposit = st.number_input("Initial Deposit", min_value=0.0, step=100.0)
    with col3:
        pin = st.text_input("PIN (optional)", type="password")
        st.write("")
        if st.button("Create Account", use_container_width=True):
            result = bank.create_account_streamlit(name, age, account_type, initial_deposit, pin)
            if result["success"]:
                st.success(f"✅ Account created! Account Number: {result['account_number']}")
            else:
                st.error(f"❌ {result['message']}")

elif choice == "Deposit":
    st.header("💰 Deposit")
    col1, col2, col3 = st.columns([2,2,1])
    with col1:
        account_number = st.number_input("Account Number", min_value=1001, step=1)
    with col2:
        amount = st.number_input("Amount", min_value=1.0, step=100.0)
    with col3:
        st.write("")
        if st.button("Deposit Funds", use_container_width=True):
            result = bank.deposit_streamlit(account_number, amount)
            if result["success"]:
                st.success(f"✅ Deposit successful! New Balance: ₹{result['balance']:.2f}")
            else:
                st.error(f"❌ {result['message']}")

elif choice == "Withdraw":
    st.header("🏧 Withdraw")
    col1, col2, col3 = st.columns([2,2,1])
    with col1:
        account_number = st.number_input("Account Number", min_value=1001, step=1)
    with col2:
        amount = st.number_input("Amount", min_value=1.0, step=100.0)
    with col3:
        st.write("")
        if st.button("Withdraw Funds", use_container_width=True):
            result = bank.withdraw_streamlit(account_number, amount)
            if result["success"]:
                st.success(f"✅ Withdrawal successful! Remaining Balance: ₹{result['balance']:.2f}")
            else:
                st.error(f"❌ {result['message']}")

elif choice == "Balance Inquiry":
    st.header("🔎 Balance Inquiry")
    account_number = st.number_input("Account Number", min_value=1001, step=1)
    if st.button("Check Balance", use_container_width=True):
        result = bank.balance_inquiry_streamlit(account_number)
        if result["success"]:
            st.markdown(
                f"""
                <div style="background-color:#2d333b;padding:20px;border-radius:10px;">
                <h4 style="color:#00BFFF;">Account Number: {result['account_number']}</h4>
                <b>Name:</b> {result['name']}<br>
                <b>Type:</b> {result['account_type']}<br>
                <b>Status:</b> {result['status']}<br>
                <b>Balance:</b> <span style="color:#00FF99;font-size:20px;">₹{result['balance']:.2f}</span>
                </div>
                """, unsafe_allow_html=True
            )
        else:
            st.warning(f"⚠️ {result['message']}")

    # Show all accounts in a table and allow CSV download
    st.markdown("### 📋 All Accounts Details")
    import pandas as pd
    all_accounts = []
    for acc in bank.accounts:
        all_accounts.append({
            "Account Number": acc.account_number,
            "Name": acc.name,
            "Age": acc.age,
            "Type": acc.account_type,
            "Balance": acc.balance,
            "Status": acc.status
        })
    if all_accounts:
        df = pd.DataFrame(all_accounts)
        st.dataframe(df, use_container_width=True)
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download All Accounts (CSV)",
            data=csv,
            file_name="all_accounts.csv",
            mime="text/csv"
        )
    else:
        st.info("No accounts found.")

elif choice == "Close Account":
    st.header("🚫 Close Account")
    col1, col2 = st.columns([2,1])
    with col1:
        account_number = st.number_input("Account Number", min_value=1001, step=1)
        pin = st.text_input("PIN (if set)", type="password")
    with col2:
        st.write("")
        if st.button("Close Account", use_container_width=True):
            result = bank.close_account_streamlit(account_number, pin)
            if result["success"]:
                st.success(f"✅ {result['message']} Final Balance: ₹{result['final_balance']:.2f}")
            else:
                st.error(f"❌ {result['message']}")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #888;'>© 2025 Talenciaglobal | Powered by Streamlit</p>", unsafe_allow_html=True)
