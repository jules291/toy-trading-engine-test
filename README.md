# toy-trading-engine-test
Created made up buy and sell order and the engine decides who trades by following some rules.
## THE RULES:

- Prices must match: The buyer offers at least what the seller asks.
- Best price goes first: A new buyer gets the cheapest waiting seller, and a new seller gets the highest-paying waiting buyer.
- Same price: Whoever arrived first goes first.
              EX: 2 sellers at 10 for x and y shares and a buyer comes at 10, whoever was first seller goes first.(Test 4 in a nutshell)
- Trade price: Price of the order that was already waiting.
- Quantity: Each match trades the smaller of the two remaining quantities. The new order can then move on to the next match.
- Leftovers: Unfilled shares wait in the order book.
- Cancellation: A waiting order with an ID can be cancelled. Each ID must be different

## LIMITATIONS:
- No market orders
- No checks for invalid input
- Order IDs are not assigned automatically
