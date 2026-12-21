class Bank:

    def __init__(self, balance: list[int]):
        self.balance = balance
        self.n = len(balance)

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not self.isValidAccount(account1) or not self.isValidAccount(account2) or not self.isValidAmount(account1, money):
            return False
        self.balance[account1-1] -= money
        self.balance[account2-1] += money
        return True


    def deposit(self, account: int, money: int) -> bool:
        if not self.isValidAccount(account):
            return False
        self.balance[account-1] += money
        return True


    def withdraw(self, account: int, money: int) -> bool:
        if not self.isValidAccount(account) or not self.isValidAmount(account, money):
            return False
        self.balance[account-1] -= money
        return True

    def isValidAccount(self, account):
        if not 1 <= account <= self.n:
            return False
        return True
    
    def isValidAmount(self, account, amount):
        if not amount <= self.balance[account-1]:
            return False
        return True
        


# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)