from open_file import open_file
from validate_file import validate_file
from validate_file_header import validate_file_header
from sorting import sort_trades
from position_calculator import position_calculator


def main():
    file_path = open_file()
    validated_file = validate_file(file_path)
    if validated_file is not None:
        with open(validated_file, "r") as csv:
            validated_trades = validate_file_header(csv)
            sorted_trades_list = sort_trades(validated_trades)
            results = position_calculator(sorted_trades_list)
            print("\n--- Position Summary ---")
            for idx, (instrument, value) in enumerate(results.items()):
                pnl = value['pnl']
                status = "PROFIT" if pnl > 0 else "LOSS" if pnl < 0 else "BREAKEVEN"
                print(
                    f"{instrument}: Quantity={value['quantity']}, "
                    f"AvgPrice={value['avg_price']:.2f}, "
                    f"PnL={pnl:.2f} ({status})"
                )


if __name__ == "__main__":
    main()
