class BankAccount:
    def __init__(self,account_num, initial_balance=0):
        self._account_num = account_num
        self.__balance = initial_balance
        self._transaction_count = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_num

    def deposit(self,amount):
        if amount <=0:
            print("the deposit has to be positive")
        else:
            self.__balance += amount
            self._transaction_count += 1

    def withdraw(self,amount):
        if amount > 0 and self.__balance - amount > 0:
            self.__balance -= amount
            self._transaction_count += 1
        else:
            print("you cannot withdraw this amount")

    def get_transaction_count(self):
        print(self._transaction_count)

j= BankAccount("54trt6r")
print(j.account_number)
print(j.balance)