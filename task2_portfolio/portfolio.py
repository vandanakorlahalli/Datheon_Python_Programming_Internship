import csv
from pathlib import Path

FOLDER = Path(__file__).parent
REPORT_FILE = FOLDER / "portfolio_summary.csv"
COLUMNS = ["symbol", "quantity", "buy", "now", "invested", "value", "gain_percent"]


def read_rows(filename):
    try:
        with open(FOLDER / filename, newline="", encoding="utf-8-sig") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        print(f"{filename} is missing. Put it next to portfolio.py.")
        raise SystemExit


def ask_number(message):
    while True:
        try:
            value = float(input(message))
        except ValueError:
            print("Please type a number.")
            continue
        if 0 < value < float("inf"):
            return value
        print("It must be more than 0.")


def ask_holdings(known_symbols, price_now):
    holdings = []
    while True:
        symbol = input("Symbol (or done): ").strip().upper()
        if symbol == "DONE":
            return holdings
        if symbol not in known_symbols:
            print("Unknown symbol. Try again.")
        elif symbol not in price_now:
            print("No price for it in prices.csv.")
        else:
            quantity = ask_number("Quantity: ")
            buy_price = ask_number("Buying price: ")
            holdings.append(
                {"symbol": symbol, "quantity": quantity, "buy": buy_price}
            )


def gain_percent(invested, value):
    return (value - invested) / invested * 100


def build_rows(holdings, price_now):
    rows = []
    for item in holdings:
        now = price_now[item["symbol"]]
        invested = item["quantity"] * item["buy"]
        value = item["quantity"] * now
        rows.append({**item, "now": now, "invested": invested,
                     "value": value,
                     "gain_percent": gain_percent(invested, value)})
    return rows


def total_row(rows):
    invested = sum(row["invested"] for row in rows)
    value = sum(row["value"] for row in rows)
    return {"symbol": "TOTAL", "invested": invested, "value": value,
            "gain_percent": gain_percent(invested, value)}


def print_report(rows, total):
    print(f"\n{'Symbol':<8}{'Qty':>5}{'Buy':>10}{'Now':>10}{'Gain':>10}")
    for row in rows:
        print(f"{row['symbol']:<8}{row['quantity']:>5g}{row['buy']:>10.2f}"
              f"{row['now']:>10.2f}{row['gain_percent']:>+9.2f}%")
    print(f"\nInvested {total['invested']:.2f}   Value {total['value']:.2f}")
    print(f"Total gain {total['gain_percent']:+.2f}%")


def format_for_csv(row):
    formatted = dict(row)
    for key in ("buy", "now", "invested", "value", "gain_percent"):
        if key in formatted:
            formatted[key] = f"{formatted[key]:.2f}"
    return formatted


def save_report(rows, total):
    try:
        with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=COLUMNS)
            writer.writeheader()
            for row in rows + [total]:
                writer.writerow(format_for_csv(row))
        print(f"Saved to {REPORT_FILE.name}")
    except PermissionError:
        print("Close portfolio_summary.csv and run the program again.")


def main():
    known_symbols = {row["Symbol"] for row in read_rows("companies.csv")}
    price_now = {row["symbol"]: float(row["price"])
                 for row in read_rows("prices.csv")}

    holdings = ask_holdings(known_symbols, price_now)
    if not holdings:
        print("No shares entered.")
        return
    rows = build_rows(holdings, price_now)
    total = total_row(rows)
    print_report(rows, total)
    save_report(rows, total)


main()