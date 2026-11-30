def can_trade(buy_price, sell_price):
    return buy_price >= sell_price


def submit_order(order, buy_orders, sell_orders):
    if order["side"] == "buy":
        same_side = buy_orders
        other_side = sell_orders
    else:
        same_side = sell_orders
        other_side = buy_orders

    while order["quantity"] > 0 and other_side:
        if order["side"] == "buy":
            best = min(other_side, key=lambda o: o["price"])
            match = can_trade(order["price"], best["price"])
        else:
            best = max(other_side, key=lambda o: o["price"])
            match = can_trade(best["price"], order["price"])

        if not match:
            break

        quantity = min(order["quantity"], best["quantity"])
        order["quantity"] -= quantity
        best["quantity"] -= quantity
        print("Traded", quantity, "at", best["price"])

        if best["quantity"] == 0:
            other_side.remove(best)

    if order["quantity"] > 0:
        same_side.append(order)

def cancel_order(order_id, buy_orders, sell_orders):
    for book in (buy_orders, sell_orders):
        for order in book:
            if order.get("id") == order_id:
                book.remove(order)
                return True
    return False