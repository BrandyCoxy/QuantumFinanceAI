import unittest
from quantum_ai.algorithms.trading_agent import QuantumTradingAgent

class TestQuantumTradingAgent(unittest.TestCase):
    def test_decision_output(self):
        agent = QuantumTradingAgent()
        decision = agent.make_trade_decision([])
        self.assertIn(decision, ["BUY", "SELL", "HOLD"])

if __name__ == "__main__":
    unittest.main()
