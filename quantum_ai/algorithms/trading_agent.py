import random
import math

class QuantumTradingAgent:
    def __init__(self):
        self.capital = 1000000
        self.portfolio = {}

    def make_trade_decision(self, market_data):
        # Simulate quantum-inspired probability-based decision
        probability_buy = math.sin(random.random() * math.pi)
        probability_sell = math.cos(random.random() * math.pi)

        if probability_buy > probability_sell:
            return "BUY"
        elif probability_sell > probability_buy:
            return "SELL"
        return "HOLD"
