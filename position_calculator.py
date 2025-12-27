def position_calculator(sorted_trades):
    positions = {}

    for trade in sorted_trades:
        symbol = trade.symbol
        side = trade.side

        try:
            trade_qty = float(trade.quantity)
            trade_price = float(trade.price)
            trade_fee = float(trade.fee)
        except ValueError:
            # Skip invalid trades
            continue

        if trade_qty <= 0 or trade_price <= 0:
            continue

        if symbol not in positions:
            positions[symbol] = {"quantity": 0, "avg_price": 0, "pnl": 0}

        pos = positions[symbol]

        if side == "BUY":
            if pos["quantity"] >= 0:
                # normal long accumulation
                total_cost = pos["quantity"] * pos["avg_price"] + \
                    trade_qty * (trade_price + trade_fee)
                pos["quantity"] += trade_qty
                pos["avg_price"] = total_cost / pos["quantity"]
            else:
                # reduce short or flip to long
                if trade_qty >= abs(pos["quantity"]):
                    realized_pnl = (pos["avg_price"] -
                                    trade_price) * abs(pos["quantity"])
                    pos["pnl"] += realized_pnl
                    pos["quantity"] = trade_qty - abs(pos["quantity"])
                    pos["avg_price"] = trade_price if pos["quantity"] > 0 else 0
                else:
                    # still short
                    realized_pnl = (pos["avg_price"] - trade_price) * trade_qty
                    pos["pnl"] += realized_pnl
                    pos["quantity"] += trade_qty
        elif side == "SELL":
            if pos["quantity"] > 0:
                if trade_qty >= pos["quantity"]:
                    # close long and possibly flip short
                    realized_pnl = (
                        trade_price - pos["avg_price"]) * pos["quantity"]
                    pos["pnl"] += realized_pnl
                    pos["quantity"] = pos["quantity"] - \
                        trade_qty  # negative if short
                    pos["avg_price"] = trade_price if pos["quantity"] < 0 else 0
                else:
                    # partial close long
                    realized_pnl = (trade_price - pos["avg_price"]) * trade_qty
                    pos["pnl"] += realized_pnl
                    pos["quantity"] -= trade_qty
            else:
                # adding to existing short
                total_cost = abs(pos["quantity"]) * \
                    pos["avg_price"] + trade_qty * trade_price
                pos["quantity"] -= trade_qty
                pos["avg_price"] = total_cost / abs(pos["quantity"])

    return positions
