import csv
from datetime import datetime
from pathlib import Path
OUTPUT_FILE = Path(__file__).with_name("portfolio_summary.csv")

def ask_number(prompt):
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid number that is zero or greater.")
            
def collect_positions():
    positions = []
    print("\nEnter each holding. Use the latest share price you have.")
    print("Type DONE when you have entered all holdings.\n")

    while True:
        ticker = input("Ticker symbol (or DONE): ").strip().upper()
        if ticker == "DONE":
            break
        if not ticker:
            print("Ticker cannot be blank.")
            continue

        buy_price = ask_number("Buy price per share: ")
        shares = ask_number("Number of shares: ")
        current_price = ask_number("Current price per share: ")
        positions.append({
            "ticker": ticker,
            "buy_price": buy_price,
            "shares": shares,
            "current_price": current_price,
        })
        print(f"Added {ticker}.\n")

    return positions

def calculate_summary(positions):
    rows = []
    for position in positions:
        invested = position["buy_price"] * position["shares"]
        market_value = position["current_price"] * position["shares"]
        gain_loss = market_value - invested
        percent_change = (gain_loss / invested * 100) if invested else 0.0
        rows.append({
            **position,
            "invested": invested,
            "market_value": market_value,
            "gain_loss": gain_loss,
            "percent_change": percent_change,
        })
    return rows

def write_csv(rows):
    columns = [
        "ticker", "buy_price", "shares", "current_price", "invested",
        "market_value", "gain_loss", "percent_change",
    ]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: round(row[key], 2) if key != "ticker" else row[key]
                             for key in columns})
                             
def display_summary(rows):
    print("\nPORTFOLIO SUMMARY")
    print("-" * 82)
    print(f"{'Ticker':<10}{'Shares':>10}{'Invested':>14}{'Market value':>16}{'Gain/Loss':>14}{'%':>10}")
    print("-" * 82)
    for row in rows:
        print(f"{row['ticker']:<10}{row['shares']:>10.2f}"
              f"{row['invested']:>14.2f}{row['market_value']:>16.2f}"
              f"{row['gain_loss']:>14.2f}{row['percent_change']:>9.2f}%")

    total_invested = sum(row["invested"] for row in rows)
    total_value = sum(row["market_value"] for row in rows)
    total_change = total_value - total_invested
    total_percent = (total_change / total_invested * 100) if total_invested else 0.0
    print("-" * 82)
    print(f"{'TOTAL':<10}{'':>10}{total_invested:>14.2f}{total_value:>16.2f}"
          f"{total_change:>14.2f}{total_percent:>9.2f}%")

def main():
    print("Stock Portfolio Performance Tracker")
    print("Prices are entered by you; this version does not fetch live market data.")
    positions = collect_positions()
    if not positions:
        print("No holdings entered. No summary was created.")
        return

    rows = calculate_summary(positions)
    display_summary(rows)
    write_csv(rows)
    print(f"\nSaved {len(rows)} holding(s) to: {OUTPUT_FILE}")
    print(f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()
