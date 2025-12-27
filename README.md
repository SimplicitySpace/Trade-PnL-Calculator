# Trade PnL Calculator

A Python project to calculate positions and realized Profit & Loss (PnL) from trade logs for multiple instruments. Handles edge cases such as zero or invalid quantities, late-arriving trades, over-sells, and position flips.

---

## **Features**

- Reads trade data from a CSV file.
- Validates file format and headers.
- Sorts trades by timestamp and trade ID.
- Tracks positions per symbol.
- Calculates realized PnL for each trade.
- Handles anomalies such as:
  - Zero quantity trades
  - Non-numeric quantities
  - Out-of-order or late trades
  - Position flips and short-selling scenarios

---

## **Project Structure**

│
├─ main.py # Entry point to run the calculator
├─ open_file.py # File selection and opening logic
├─ validate_file.py # CSV file validation
├─ validate_file_header.py# Header validation
├─ sorting.py # Sorting trades
├─ position_calculator.py # Position & PnL calculation
├─ data_house.csv # Example input CSV
└─ README.md # Project documentation

## **Create a virtual environment (optional but recommended):**

python -m venv .venv
source .venv/bin/activate # Linux/macOS
.venv\Scripts\activate # Windows

## **Run the program**

python main.py

<!-- --- Position Summary --- -->

AAPL: Quantity=-50.0, AvgPrice=185.12, PnL=-158.30 (LOSS)
MSFT: Quantity=0.0, AvgPrice=0.00, PnL=-959.00 (LOSS)
GOOG: Quantity=-5.0, AvgPrice=139.60, PnL=-9.40 (LOSS)
TSLA: Quantity=-10.0, AvgPrice=177.90, PnL=-22.55 (LOSS)
