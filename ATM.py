
from abc import ABC, abstractmethod
from datetime import datetime
from database import get_connection, initialize_database


class BankAccount(ABC):

    def __init__(self):
        initialize_database()
        self.transactions = []
        self.load_transactions()

    @abstractmethod
    def security(self, password):
        pass

    def verify_pin(self, pin):
        return pin == "1515"

    def get_balance(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT balance FROM account WHERE id = 1")
        result = cursor.fetchone()

        conn.close()
        return result[0] if result else 0.0

    def deposit(self, amount):
        if amount <= 0:
            return False, "Invalid deposit amount."

        new_balance = self.get_balance() + amount
        self.save_transaction("Deposit", amount, new_balance)

        return True, "Deposit Successfully Completed!"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Invalid withdrawal amount."

        current_balance = self.get_balance()

        if amount > current_balance:
            return False, "Insufficient Balance."

        new_balance = current_balance - amount
        self.save_transaction("Withdrawal", amount, new_balance)

        return True, "Withdrawal Successfully Completed!"

    def save_transaction(self, transaction_type, amount, balance):
        conn = get_connection()
        cursor = conn.cursor()

        date = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        cursor.execute(
            "UPDATE account SET balance = ? WHERE id = 1",
            (balance,)
        )

        cursor.execute("""
            INSERT INTO transactions (date, type, amount, balance)
            VALUES (?, ?, ?, ?)
        """, (date, transaction_type, amount, balance))

        conn.commit()
        conn.close()

        self.load_transactions()

    def load_transactions(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT date, type, amount, balance
            FROM transactions
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()
        conn.close()

        self.transactions = [
            {
                "Date": row[0],
                "Type": row[1],
                "Amount": row[2],
                "Balance": row[3]
            }
            for row in rows
        ]

    def get_transactions(self):
        return self.transactions.copy()


class ATM(BankAccount):

    def security(self, password):
        return password == "7983"
