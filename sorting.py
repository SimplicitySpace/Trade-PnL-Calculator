
def sort_trades(valid_trades):
    return sorted(valid_trades, key=lambda t: (t.time_stamp, t.trade_id))
