class Operator:
    def __init__(self, ID: int, talking_charge: float, message_cost: float, network_charge: float, discount_rate: int):
        self.ID = ID
        self.talkingCharge = talking_charge
        self.messageCost = message_cost
        self.networkCharge = network_charge
        self.discountRate = discount_rate

    def calculateTalkingCost(self, minute: int, customer) -> float:
        cost = minute * self.talkingCharge
        if customer.age < 18 or customer.age > 65:
            cost *= (100 - self.discountRate) / 100
        return cost

    def calculateMessageCost(self, quantity: int, customer, other) -> float:
        cost = quantity * self.messageCost
        if customer.operator.ID == other.operator.ID:
            cost *= (100 - self.discountRate) / 100
        return cost

    def calculateNetworkCost(self, amount: float) -> float:
        return amount * self.networkCharge
