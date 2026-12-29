"""
Stock Portfolio Tracker - Task 2
A simple console program to calculate stock portfolio investment.
"""
import csv
from datetime import datetime
from stocks import STOCK_PRICES


def show_available_stocks():
    print("\nAVAILABLE STOCKS")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<10} Rs. {price:,.2f}")
    print("-" * 30)


def get_quantity():
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                return quantity
            print("Quantity must be greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")


def add_stock(portfolio):
    show_available_stocks()
    symbol = input("Enter stock symbol: ").strip().upper()

    if symbol not in STOCK_PRICES:
        print("Invalid stock symbol. Please choose from the list.")
        return

    quantity = get_quantity()
    portfolio[symbol] = portfolio.get(symbol, 0) + quantity
    print(f"{quantity} share(s) of {symbol} added successfully.")


def display_portfolio(portfolio):
    if not portfolio:
        print("\nYour portfolio is empty.")
        return 0

    print("\n" + "=" * 58)
    print("                  STOCK PORTFOLIO")
    print("=" * 58)
    print(f"{'Stock':<12}{'Price (Rs.)':>15}{'Quantity':>12}{'Value (Rs.)':>17}")
    print("-" * 58)

    total = 0
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        print(f"{symbol:<12}{price:>15,.2f}{quantity:>12}{value:>17,.2f}")

    print("-" * 58)
    print(f"TOTAL INVESTMENT: Rs. {total:,.2f}")
    print("=" * 58)
    return total


def save_to_csv(portfolio, total):
    if not portfolio:
        print("Nothing to save. Add stocks first.")
        return

    filename = "portfolio_report.csv"
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Price (Rs.)", "Quantity", "Total Value (Rs.)"])
            for symbol, quantity in portfolio.items():
                price = STOCK_PRICES[symbol]
                writer.writerow([symbol, price, quantity, price * quantity])
            writer.writerow([])
            writer.writerow(["TOTAL INVESTMENT", "", "", total])
            writer.writerow(["Generated On", datetime.now().strftime("%d-%m-%Y %H:%M:%S")])
        print(f"Report saved successfully: {filename}")
    except OSError as error:
        print("File could not be saved:", error)


def main():
    portfolio = {}
    print("=" * 42)
    print("        STOCK PORTFOLIO TRACKER")
    print("=" * 42)
    print("Note: These are sample prices, not live market prices.")

    while True:
        print("\nMAIN MENU")
        print("1. View available stocks")
        print("2. Add stock")
        print("3. View portfolio and total investment")
        print("4. Save portfolio to CSV")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_available_stocks()
        elif choice == "2":
            add_stock(portfolio)
        elif choice == "3":
            display_portfolio(portfolio)
        elif choice == "4":
            total = display_portfolio(portfolio)
            save_to_csv(portfolio, total)
        elif choice == "5":
            print("Thank you for using Stock Portfolio Tracker!")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


if __name__ == "__main__":
    main()
