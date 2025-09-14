from bill import Bill
from operator import Operator

class Customer:
    def __init__(self, ID: int, name: str, age: int, operator: Operator, bill: Bill):
        self.ID = ID
        self.name = name
        self.age = age
        self.operator = operator
        self.bill = bill

    def talk(self, minute: int, other):
        cost = self.operator.calculateTalkingCost(minute, self)
        if self.bill.check(cost):
            self.bill.add(cost)
            print(f"{self.name} говорив {minute} хв з {other.name}. Вартість: {cost:.2f}")
        else:
            print(f"{self.name} не може подзвонити — перевищено ліміт.")

    def message(self, quantity: int, other):
        cost = self.operator.calculateMessageCost(quantity, self, other)
        if self.bill.check(cost):
            self.bill.add(cost)
            print(f"{self.name} надіслав {quantity} повідомлень {other.name}. Вартість: {cost:.2f}")
        else:
            print(f"{self.name} не може відправити повідомлення — перевищено ліміт.")

    def connection(self, amount: float):
        cost = self.operator.calculateNetworkCost(amount)
        if self.bill.check(cost):
            self.bill.add(cost)
            print(f"{self.name} використав {amount} MB інтернету. Вартість: {cost:.2f}")
        else:
            print(f"{self.name} не може підключитись до інтернету — перевищено ліміт.")

    def getAge(self): return self.age
    def setAge(self, age): self.age = age

    def getOperator(self): return self.operator
    def setOperator(self, operator: Operator): self.operator = operator

    def getBill(self): return self.bill
    def setBill(self, bill: Bill): self.bill = bill
