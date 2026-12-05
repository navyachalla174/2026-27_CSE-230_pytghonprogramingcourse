class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._branch = ____  # protected, e.g. "Main"
        self.____ = balance  # private, e.g. __balance

    def get_balance(self):
        return self.____

acc = BankAccount("Sita", 1000)
print(acc.owner, acc.____)
print("Balance:", acc.____())
# print(acc.__balance)  # would fail from outside