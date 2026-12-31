class Bank:

    def __init__(self, balance: list[int]):
        self.balances = {}
        for i, bal in enumerate(balance):
            self.balances[i+1] = bal

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not account1 in self.balances or not account2 in self.balances or money < 0:
            return False
        if self.balances[account1] - money >= 0:
            self.balances[account1] -= money
            self.balances[account2] += money
            return True
        return False
        
    def deposit(self, account: int, money: int) -> bool:
        if not account in self.balances or money < 0:
            return False
        self.balances[account] += money
        return True

    def withdraw(self, account: int, money: int) -> bool:
        if not account in self.balances or self.balances[account] - money < 0:
            return False
        self.balances[account] -= money
        return True
        


# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)