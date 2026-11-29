from enginesecondversion import submit_order


def order(side, price, quantity):
    return {"side": side, "price": price, "quantity": quantity}


print("Test 1: prices don't match")
buys, sells = [], []
submit_order(order("sell", 12, 5), buys, sells)
submit_order(order("buy", 10, 5), buys, sells)
assert buys == [order("buy", 10, 5)]
assert sells == [order("sell", 12, 5)]

print("Test 2: buyer takes cheapest seller first")
buys, sells = [], []
submit_order(order("sell", 11, 3), buys, sells)
submit_order(order("sell", 9, 4), buys, sells)
submit_order(order("buy", 12, 5), buys, sells)
assert buys == []
assert sells == [order("sell", 11, 2)]

print("Test 3: seller takes highest buyer first")
buys, sells = [], []
submit_order(order("buy", 10, 2), buys, sells)
submit_order(order("buy", 16, 2), buys, sells)
submit_order(order("sell", 7, 3), buys, sells)
assert buys == [order("buy", 10, 1)]
assert sells == []

print("Test 4: same price, earlier order goes first")
buys, sells = [], []
submit_order(order("sell", 10, 3), buys, sells)
submit_order(order("sell", 10, 5), buys, sells)
submit_order(order("buy", 10, 4), buys, sells)
assert buys == []
assert sells == [order("sell", 10, 4)]

print("All tests passed!")