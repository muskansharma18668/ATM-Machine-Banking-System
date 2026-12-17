# ATM Banking System

A Python-based ATM Banking Simulator developed using Object-Oriented Programming, Streamlit and SQLite.

## Project Overview

This project simulates the basic operations of an ATM machine through an interactive user interface. Users can authenticate using a PIN and perform banking transactions such as deposits, withdrawals, balance inquiries and transaction history viewing.

## Features

- Interactive ATM-style user interface
- PIN authentication
- PIN attempt restriction
- Cash withdrawal
- Cash deposit
- Balance inquiry
- Mini statement
- SQLite database integration
- Transaction receipt download
- Transaction history export to CSV
- Persistent account balance and transaction records

## Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Object-Oriented Programming

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/ATM-Machine-Banking-System.git
   ```

2. Navigate to the project folder:

   ```bash
   cd ATM-Machine-Banking-System
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## Project Structure

```text
ATM-Machine-Banking-System/
│
├── ATM.py
├── app.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Disclaimer

This project is an educational ATM simulator. It does not connect to real banking systems or process real financial transactions.
