# Stock Portfolio Tracker - Task 2

## Project Overview
A menu-driven Python console application. Users enter stock symbols and
quantities. The program uses a hardcoded dictionary of sample prices to
calculate each stock value and the total portfolio investment.

**Note:** Prices are sample values for practice, not live market prices.

## Features
- View available stocks and their prices.
- Add stocks by symbol and quantity.
- Add more shares of a stock already selected.
- Calculate and display total investment.
- Save portfolio details to `portfolio_report.csv`.
- Validate stock symbols and quantities.

## Project Structure
- `main.py` - main program and menu
- `stocks.py` - hardcoded stock-price dictionary
- `README.md` - project instructions
- `requirements.txt` - dependency information
- `.gitignore` - ignores generated files

## Requirements
Python 3.8 or later. No external packages are needed.

## Run in VS Code
1. Extract the ZIP file.
2. Open the `Stock_Portfolio_Tracker` folder in VS Code.
3. Open Terminal > New Terminal.
4. Run `python main.py` (or `py main.py` on Windows).

## How to Use
1. Enter `1` to view available stock symbols.
2. Enter `2` to add a stock. Example symbol: `AAPL`.
3. Enter the quantity as a positive whole number.
4. Enter `3` to view the portfolio and total investment.
5. Enter `4` to save the report as a CSV file.
6. Enter `5` to exit.

## Sample Prices
| Symbol | Sample Price |
|---|---:|
| AAPL | Rs. 15,000 |
| TSLA | Rs. 21,000 |
| GOOGL | Rs. 12,000 |
| MSFT | Rs. 18,000 |
| AMZN | Rs. 16,000 |

## Formula
Stock Value = Stock Price x Quantity

Total Investment = Sum of all stock values

## Python Concepts Used
- Dictionary: stores stock symbols and prices.
- Input/output: accepts user input and displays results.
- Arithmetic: multiplies price by quantity and adds totals.
- Loops: keeps the menu running.
- If-else: handles menu choices and stock validation.
- Functions: organizes the program into reusable parts.
- File handling: saves results using the built-in `csv` module.

## Important
The portfolio is stored in memory while the program is running. Save the CSV
before exiting if you want to keep a report. The project does not use a live
stock-market API.
