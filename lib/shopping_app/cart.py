class Cart:
    from item_manager import show_items
    from ownable import set_owner

    def __init__(self, owner):
        self.set_owner(owner)
        self.items = []

    def items_list(self):
        return self.items

    def add(self, item):
        self.items.append(item)

    def total_amount(self):
        price_list = []
        for item in self.items:
            price_list.append(item.price)
        return sum(price_list)

    def check_out(self):
        if self.owner.wallet.balance < self.total_amount():
            print("Not enough balance in the wallet.")
            return

        for item in self.items:
            price = item.price

            paid_amount = self.owner.wallet.withdraw(price)
            if paid_amount:
                item.owner.wallet.deposit(paid_amount)

            item.set_owner(self.owner)

        self.items = []
               # Remove this pass when implementing the check_out method.
        # Requirements
        #   - The purchase amount for all items in the cart (Cart#items) must be transferred
        #     from the cart owner's wallet to each item's owner's wallet.
        #   - Ownership of all items in the cart (Cart#items) must be transferred to the cart owner.
        #   - The cart contents (Cart#items) must become empty.
        # Hints
        #   - Cart owner's wallet ==> self.owner.wallet
        #   - Item owner's wallet ==> item.owner.wallet
        #   - "Money is transferred" means: withdraw that amount from one wallet
        #     and deposit that amount into another wallet.
        #   - Transferring item ownership to the cart owner ==> rewrite the owner (item.owner = ?)
