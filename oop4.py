class BankAccount:
    def __init__(self,account_number,account_holder,balance):
        self.account_number=account_number
        self._account_holder = account_holder
        self.__balance = balance

    def deposit_amount(self,dep):
        self.__balance += dep

    def withdraw(self,amount):
        if self.__balance > amount:
            self.__balance -= amount

    def get_balance(self):
        print(f"the balance is {self.__balance}")
s1=BankAccount(243534, "jon",20000)
s1.withdraw(13000)
s1.get_balance()


