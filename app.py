
import streamlit as st
from ATM import ATM
from datetime import datetime
import pandas as pd


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ATM Banking System",
    page_icon="🏦",
    layout="centered"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #101827;
    color: white;
}

.main .block-container {
    max-width: 750px;
    padding-top: 25px;
}

.atm-header {
    background: linear-gradient(135deg, #172B4D, #243F65);
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #42658d;
    margin-bottom: 20px;
}

.atm-header h1 {
    color: white;
    margin: 0;
}

.atm-header p {
    color: #b9d5ef;
    margin-top: 7px;
}

.atm-screen {
    background: linear-gradient(135deg, #dcefff, #b8d9f3);
    color: #102b48;
    padding: 25px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 20px;
    min-height: 130px;
    border: 5px solid #42658d;
}

.atm-screen h2 {
    color: #102b48;
}

.atm-screen p {
    color: #294d70;
    font-size: 17px;
}

div.stButton > button {
    width: 100%;
    border-radius: 9px;
    height: 48px;
    font-weight: bold;
    border: 1px solid #42658d;
    background: #203c60;
    color: white;
}

div.stButton > button:hover {
    background: #24A8E0;
    color: white;
    border-color: #24A8E0;
}

div[data-testid="stMetric"] {
    background: #203c60;
    padding: 15px;
    border-radius: 10px;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: white;
}

.footer {
    text-align: center;
    color: #9eb4ca;
    margin-top: 30px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "atm" not in st.session_state:
    st.session_state.atm = ATM()

if "screen" not in st.session_state:
    st.session_state.screen = "welcome"

if "pin_buffer" not in st.session_state:
    st.session_state.pin_buffer = ""

if "pin_attempts" not in st.session_state:
    st.session_state.pin_attempts = 0

if "card_blocked" not in st.session_state:
    st.session_state.card_blocked = False

if "message" not in st.session_state:
    st.session_state.message = ""

if "last_transaction" not in st.session_state:
    st.session_state.last_transaction = None

if "receipt" not in st.session_state:
    st.session_state.receipt = ""


atm = st.session_state.atm


# ---------------- HELPER FUNCTIONS ----------------

def show_screen(title, description=""):
    st.markdown(
        f"""
        <div class="atm-screen">
            <h2>{title}</h2>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def add_pin_digit(digit):
    if len(st.session_state.pin_buffer) < 4:
        st.session_state.pin_buffer += str(digit)


def clear_pin():
    st.session_state.pin_buffer = ""


def delete_pin_digit():
    st.session_state.pin_buffer = st.session_state.pin_buffer[:-1]


def verify_user_pin():

    if st.session_state.card_blocked:
        st.session_state.message = "Your card is blocked!"
        return

    if atm.verify_pin(st.session_state.pin_buffer):

        st.session_state.pin_attempts = 0
        st.session_state.pin_buffer = ""
        st.session_state.message = ""
        st.session_state.screen = "menu"

    else:

        st.session_state.pin_attempts += 1

        remaining = 3 - st.session_state.pin_attempts

        st.session_state.pin_buffer = ""

        if remaining <= 0:
            st.session_state.card_blocked = True
            st.session_state.message = (
                "CARD BLOCKED! Please contact your bank."
            )
        else:
            st.session_state.message = (
                f"Incorrect PIN! {remaining} attempts remaining."
            )


def create_receipt(transaction_type, amount):

    balance = atm.get_balance()

    receipt = f"""
================================
          ATM RECEIPT
================================

Date: {datetime.now().strftime("%d-%m-%Y")}
Time: {datetime.now().strftime("%I:%M:%S %p")}

Transaction: {transaction_type}
Amount: Rs. {amount:,.2f}

Available Balance: Rs. {balance:,.2f}

================================
       THANK YOU FOR BANKING
================================

This is a simulated ATM receipt.
Not valid for real banking.
"""

    st.session_state.receipt = receipt


def complete_transaction(transaction_type, amount):

    if transaction_type == "Deposit":
        success, message = atm.deposit(float(amount))

    else:
        success, message = atm.withdraw(float(amount))

    st.session_state.message = message

    if success:
        create_receipt(transaction_type, amount)
        st.session_state.last_transaction = {
            "type": transaction_type,
            "amount": float(amount)
        }
        st.session_state.screen = "receipt"


def eject_card():

    st.session_state.pin_buffer = ""
    st.session_state.message = ""
    st.session_state.last_transaction = None

    if not st.session_state.card_blocked:
        st.session_state.pin_attempts = 0

    st.session_state.screen = "thankyou"


# ---------------- ATM HEADER ----------------

st.markdown("""
<div class="atm-header">
    <h1>🏦 SMART ATM BANKING</h1>
    <p>Secure • Simple • Smart Banking Experience</p>
</div>
""", unsafe_allow_html=True)


# ---------------- WELCOME SCREEN ----------------

if st.session_state.screen == "welcome":

    show_screen(
        "WELCOME TO SMART ATM",
        "Please insert your ATM card to continue."
    )

    st.markdown("### 💳 ATM Card")

    st.info("This is a simulated ATM machine for educational purposes.")

    if st.button("INSERT ATM CARD", use_container_width=True):

        if st.session_state.card_blocked:
            st.session_state.message = "Your card is blocked!"
            st.session_state.screen = "blocked"
        else:
            st.session_state.screen = "pin"
            st.session_state.message = ""

        st.rerun()


# ---------------- PIN SCREEN ----------------

elif st.session_state.screen == "pin":

    if st.session_state.card_blocked:
        st.session_state.screen = "blocked"
        st.rerun()

    show_screen(
        "ENTER YOUR ATM PIN",
        "Please enter your 4-digit security PIN."
    )

    st.markdown("### 🔐 PIN")

    pin_display = "● " * len(st.session_state.pin_buffer)

    st.markdown(
        f"""
        <div style="
            background:white;
            color:#102b48;
            padding:15px;
            text-align:center;
            border-radius:10px;
            font-size:28px;
            letter-spacing:8px;
            margin-bottom:15px;">
            {pin_display if pin_display else "____"}
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.message:
        st.error(st.session_state.message)

    st.caption(
        f"Incorrect attempts: {st.session_state.pin_attempts}/3"
    )

    # Numeric keypad

    keypad = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"],
        ["CLEAR", "0", "DELETE"]
    ]

    for row_index, row in enumerate(keypad):

        columns = st.columns(3)

        for col_index, key in enumerate(row):

            with columns[col_index]:

                if st.button(key, key=f"key_{row_index}_{col_index}"):

                    if key == "CLEAR":
                        clear_pin()

                    elif key == "DELETE":
                        delete_pin_digit()

                    else:
                        add_pin_digit(key)

                    st.rerun()

    if st.button("ENTER PIN", use_container_width=True):

        if len(st.session_state.pin_buffer) != 4:
            st.warning("Please enter a 4-digit PIN.")
        else:
            verify_user_pin()

        st.rerun()

    if st.button("CANCEL / EJECT CARD"):
        eject_card()
        st.rerun()


# ---------------- BLOCKED SCREEN ----------------

elif st.session_state.screen == "blocked":

    show_screen(
        "CARD BLOCKED",
        "Your card has been blocked after 3 incorrect PIN attempts."
    )

    st.error("Access denied.")

    st.warning(
        "This is a simulated security restriction. "
        "Please contact the bank in a real banking system."
    )

    if st.button("BACK TO WELCOME SCREEN"):
        st.session_state.screen = "welcome"
        st.rerun()


# ---------------- MAIN MENU ----------------

elif st.session_state.screen == "menu":

    show_screen(
        "MAIN MENU",
        "Please select your transaction."
    )

    st.markdown("### Select Transaction")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("💵 CASH WITHDRAWAL"):
            st.session_state.screen = "withdraw"
            st.session_state.message = ""
            st.rerun()

        if st.button("💰 CASH DEPOSIT"):
            st.session_state.screen = "deposit"
            st.session_state.message = ""
            st.rerun()

    with col2:

        if st.button("📊 BALANCE INQUIRY"):
            st.session_state.screen = "balance"
            st.rerun()

        if st.button("📄 MINI STATEMENT"):
            st.session_state.screen = "statement"
            st.rerun()

    st.divider()

    if st.button("🚪 EJECT CARD"):
        eject_card()
        st.rerun()


# ---------------- BALANCE SCREEN ----------------

elif st.session_state.screen == "balance":

    show_screen(
        "BALANCE INQUIRY",
        "Your available account balance is:"
    )

    st.metric(
        "AVAILABLE BALANCE",
        f"₹ {atm.get_balance():,.2f}"
    )

    if st.button("BACK TO MAIN MENU"):
        st.session_state.screen = "menu"
        st.rerun()


# ---------------- WITHDRAWAL SCREEN ----------------

elif st.session_state.screen == "withdraw":

    show_screen(
        "CASH WITHDRAWAL",
        "Select or enter your withdrawal amount."
    )

    st.markdown("### Quick Cash")

    amounts = [500, 1000, 2000, 5000]

    columns = st.columns(2)

    for index, amount in enumerate(amounts):

        with columns[index % 2]:

            if st.button(f"₹ {amount:,}", key=f"withdraw_{amount}"):

                complete_transaction("Withdrawal", amount)
                st.rerun()

    st.divider()

    st.markdown("### Custom Amount")

    custom_amount = st.number_input(
        "Enter withdrawal amount (₹)",
        min_value=0.0,
        step=500.0,
        key="withdraw_amount"
    )

    if st.button("CONFIRM WITHDRAWAL"):

        if custom_amount <= 0:
            st.error("Please enter a valid amount.")
        else:
            complete_transaction("Withdrawal", custom_amount)
            st.rerun()

    if st.button("BACK TO MAIN MENU"):
        st.session_state.screen = "menu"
        st.rerun()


# ---------------- DEPOSIT SCREEN ----------------

elif st.session_state.screen == "deposit":

    show_screen(
        "CASH DEPOSIT",
        "Enter the amount you want to deposit."
    )

    deposit_amount = st.number_input(
        "Deposit Amount (₹)",
        min_value=0.0,
        step=500.0,
        key="deposit_amount"
    )

    if st.button("CONFIRM DEPOSIT"):

        if deposit_amount <= 0:
            st.error("Please enter a valid amount.")
        else:
            complete_transaction("Deposit", deposit_amount)
            st.rerun()

    if st.button("BACK TO MAIN MENU"):
        st.session_state.screen = "menu"
        st.rerun()


# ---------------- MINI STATEMENT ----------------


# ---------------- MINI STATEMENT ----------------

elif st.session_state.screen == "statement":

    show_screen(
        "MINI STATEMENT",
        "Your recent ATM transactions."
    )

    transactions = atm.get_transactions()

    if transactions:

        # Latest 5 transactions
        for transaction in transactions[:5]:

            with st.container(border=True):

                st.write(f"📅 {transaction['Date']}")
                st.write(f"Type: {transaction['Type']}")
                st.write(
                    f"Amount: ₹ {transaction['Amount']:,.2f}"
                )
                st.write(
                    f"Balance: ₹ {transaction['Balance']:,.2f}"
                )

        st.divider()

        # Download complete transaction history
        df = pd.DataFrame(transactions)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 DOWNLOAD FULL TRANSACTION HISTORY",
            data=csv_data,
            file_name="ATM_Transaction_History.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:
        st.info("No transactions available.")

    if st.button("BACK TO MAIN MENU"):
        st.session_state.screen = "menu"
        st.rerun()


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    SMART ATM BANKING SYSTEM | BCA PROJECT<br>
    Educational ATM Simulator - Not a real banking service
</div>
""", unsafe_allow_html=True)
