class CashRegister:
    """Simulates a cash register for an e-commerce site."""
 
    def __init__(self, discount=0):
        # Uses the property setter below, so invalid input is validated.
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []
 
    @property
    def discount(self):
        return self._discount
 
    @discount.setter
    def discount(self, value):
        # Discount must be an integer from 0 to 100 inclusive.
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            self._discount = 0
            print("Not valid discount")
 
    def add_item(self, item, price, quantity=1):
        """Add `quantity` copies of `item` at `price` each to the register."""
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )
 
    def apply_discount(self):
        """Take the discount percentage off the current total."""
        if not self.previous_transactions or self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total = int(self.total * (1 - self.discount / 100))
        print(f"After the discount, the total comes to ${self.total}.")
 
    def void_last_transaction(self):
        """Undo the most recent add_item call."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        # Remove the items that transaction added (they are the last `quantity` entries).
        if last["quantity"] > 0:
            del self.items[-last["quantity"]:]
        if not self.previous_transactions:
            self.total = 0
 
