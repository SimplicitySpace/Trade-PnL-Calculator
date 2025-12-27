from datetime import datetime
from collections import namedtuple


def validationErrorWarning(header, expected_header, received_header):
    return (
        f"{header} appears wrong, "
        f"expected header format = {expected_header}, "
        f"got = {received_header}"
    )


def validate_file_header(file_handle):

    first_line = next(file_handle)
    parts = first_line.strip().split(",")
    valid_trades = []

    expected_headers = [
        "time_stamp",
        "trade_id",
        "symbol",
        "side",
        "quantity",
        "price",
        "fee",
        "fee_currency",
        "order_id",
        "notes",
    ]

    if len(parts) != len(expected_headers):
        raise Exception(
            f"Header length mismatch. Expected {len(expected_headers)} columns, "
            f"got {len(parts)}"
        )

    for idx, (expected, received) in enumerate(zip(expected_headers, parts)):
        if expected != received:
            raise Exception(
                validationErrorWarning(
                    header=f"Column {idx}",
                    expected_header=expected,
                    received_header=received,
                )
            )

    for line_no, line in enumerate(file_handle, start=2):

        row = line.strip().split(",")

        if len(row) != len(parts):
            raise Exception(
                f"Inconsistent row length at line {line_no}. "
                f"Expected {len(parts)} but got {len(row)}"
            )

        (
            time_stamp,
            trade_id,
            symbol,
            side,
            quantity,
            price,
            fee,
            fee_currency,
            order_id,
            notes,
        ) = row
        try:
            if time_stamp.endswith("Z"):
                time_stamp = time_stamp[:-1] + "+00:00"
            dt_object = datetime.fromisoformat(time_stamp)
        except Exception:
            raise Exception(
                f"Date parsing failed at line {line_no}: {time_stamp}"
            )

        if not trade_id:
            raise ValueError(f"Missing trade_id at line {line_no}")

        if not symbol:
            raise ValueError(f"Missing symbol at line {line_no}")

        if side not in {"BUY", "SELL"}:
            raise ValueError(
                f"Invalid side at line {line_no}: {side}"
            )

        try:
            quantity = float(quantity)
            if quantity == 0:
                continue
        except ValueError:
            continue

        try:
            price = float(price)
            if price < 0:
                continue
        except ValueError:
            raise ValueError(
                f"Invalid price at line {line_no}: {price}"
            )

        try:
            fee = float(fee)
            if fee < 0:
                continue
        except ValueError:
            raise ValueError(
                f"Invalid fee at line {line_no}: {fee}"
            )

        if not fee_currency:
            raise ValueError(
                f"Missing fee_currency at line {line_no}"
            )

        if not order_id:
            raise ValueError(
                f"Missing order_id at line {line_no}"
            )
        Trade = namedtuple("Trade", ["time_stamp", "trade_id", "symbol", "side",
                           "quantity", "price", "fee", "fee_currency", "order_id", "notes"])
        trade_record = Trade(dt_object, trade_id, symbol, side,
                             quantity, price, fee, fee_currency, order_id, notes)
        valid_trades.append(trade_record)
    return valid_trades
