class Item:
    from ownable import set_owner

    instances = []

    def __init__(self, name, price, owner=None):
        self.name = name
        self.price = price
        self.set_owner(owner)
        # When an Item instance is created, that instance (self) is stored
        # in the class variable named instances.
        Item.instances.append(self)

    def label(self):
        return {"name": self.name, "price": self.price}

    @staticmethod
    def item_all():
        # Returns instances, meaning Item.item_all() returns all Item
        # instances created so far.
        return Item.instances
