class Bill:
    def __init__(self, limiting_amount: float):
        self.limitingAmount = limiting_amount
        self.currentDebt = 0.0

    def check(self, amount: float) -> bool:
        return self.currentDebt + amount <= self.limitingAmount

    def add(self, amount: float):
        self.currentDebt += amount

    def pay(self, amount: float):
        self.currentDebt -= amount
        if self.currentDebt < 0:
            self.currentDebt = 0

    def changeTheLimit(self, amount: float):
        self.limitingAmount = amount

    def getLimitingAmount(self) -> float:
        return self.limitingAmount

    def getCurrentDebt(self) -> float:
        return self.currentDebt
