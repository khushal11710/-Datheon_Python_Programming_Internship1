
import csv
import os
from datetime import datetime

# STEP 1: Load stock prices
def load_stock_prices(filename):

    prices = {}

    if not os.path.exists(filename):
        print("Stock price file not found!")
        return prices

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                ticker = row["ticker"].strip().upper()
                current_price = float(row["current_price"])

                if current_price <= 0:
                    continue

                prices[ticker] = current_price

    except (ValueError, KeyError, OSError) as error:
        print("Error reading stock price file:", error)

    return prices


# STEP 2: Get portfolio details
def get_portfolio(prices):

    portfolio = []

    while True:

        ticker = input(
            "\nEnter stock ticker (or DONE to finish): "
        ).strip().upper()

        if ticker == "DONE":
            break

        if not ticker:
            print("Ticker cannot be empty!")
            continue

        try:
            buy_price = float(input("Enter buying price: "))
            quantity = int(input("Enter number of shares: "))

            if buy_price <= 0 or quantity <= 0:
                print("Price and quantity must be positive.")
                continue

        except ValueError:
            print("Enter valid numeric values!")
            continue

        if ticker in prices:
            current_price = prices[ticker]

        else:
            print("Ticker not found in sample dataset.")

            try:
                current_price = float(
                    input("Enter current stock price manually: ")
                )

                if current_price <= 0:
                    print("Price must be positive.")
                    continue

            except ValueError:
                print("Invalid current price!")
                continue

        portfolio.append({
            "ticker": ticker,
            "buy_price": buy_price,
            "quantity": quantity,
            "current_price": current_price
        })

    return portfolio


# STEP 3: Calculate performance
def calculate_performance(portfolio):

    results = []
    total_investment = 0
    total_market_value = 0

    for stock in portfolio:

        buy_price = stock["buy_price"]
        quantity = stock["quantity"]
        current_price = stock["current_price"]

        investment = buy_price * quantity
        market_value = current_price * quantity

        profit_loss = market_value - investment
        percentage = (profit_loss / investment) * 100

        total_investment += investment
        total_market_value += market_value

        results.append({
            "ticker": stock["ticker"],
            "buy_price": buy_price,
            "quantity": quantity,
            "current_price": current_price,
            "investment": investment,
            "market_value": market_value,
            "profit_loss": profit_loss,
            "percentage": percentage
        })

    return results, total_investment, total_market_value


# STEP 4: Display results
def display_results(results, total_investment,
                    total_market_value):

    print("\n========== PORTFOLIO REPORT ==========")

    print(
        f"{'STOCK':<12}"
        f"{'INVESTED':>12}"
        f"{'VALUE':>12}"
        f"{'P/L':>12}"
        f"{'P/L %':>10}"
    )

    print("-" * 58)

    for stock in results:

        print(
            f"{stock['ticker']:<12}"
            f"{stock['investment']:>12.2f}"
            f"{stock['market_value']:>12.2f}"
            f"{stock['profit_loss']:>12.2f}"
            f"{stock['percentage']:>9.2f}%"
        )

    profit_loss = total_market_value - total_investment

    percentage = (
        profit_loss / total_investment * 100
        if total_investment else 0
    )

    print("-" * 58)
    print(f"Total Investment: Rs. {total_investment:.2f}")
    print(f"Current Value: Rs. {total_market_value:.2f}")
    print(f"Total Profit/Loss: Rs. {profit_loss:.2f}")
    print(f"Overall Return: {percentage:.2f}%")


# STEP 5: Save results in CSV
def save_to_csv(results, total_investment,
                total_market_value):

    filename = "portfolio_summary.csv"

    file_exists = os.path.exists(filename)

    write_header = (
        not file_exists or os.path.getsize(filename) == 0
    )

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    profit_loss = total_market_value - total_investment

    percentage = (
        profit_loss / total_investment * 100
        if total_investment else 0
    )

    fields = [
        "timestamp", "type", "ticker",
        "buy_price", "quantity", "current_price",
        "investment", "market_value",
        "profit_loss", "percentage"
    ]

    try:
        with open(filename, "a", newline="") as file:

            writer = csv.DictWriter(
                file, fieldnames=fields
            )

            if write_header:
                writer.writeheader()

            for stock in results:
                writer.writerow({
                    "timestamp": timestamp,
                    "type": "Holding",
                    **stock
                })

            writer.writerow({
                "timestamp": timestamp,
                "type": "TOTAL",
                "ticker": "PORTFOLIO",
                "buy_price": "",
                "quantity": "",
                "current_price": "",
                "investment": total_investment,
                "market_value": total_market_value,
                "profit_loss": profit_loss,
                "percentage": percentage
            })

        print("\nPortfolio summary saved successfully!")

    except OSError as error:
        print("Unable to save CSV:", error)


# STEP 6: Main program
def main():

    print("STOCK PORTFOLIO PERFORMANCE TRACKER")
    print("-----------------------------------")

    prices = load_stock_prices("stock_prices.csv")

    if not prices:
        print("No sample stock prices available.")
        return

    portfolio = get_portfolio(prices)

    if not portfolio:
        print("No stocks entered. Exiting program.")
        return

    results, total_investment, total_market_value = (
        calculate_performance(portfolio)
    )

    display_results(
        results,
        total_investment,
        total_market_value
    )

    save_to_csv(
        results,
        total_investment,
        total_market_value
    )


if __name__ == "__main__":
    main()
