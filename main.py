import sys
from quantum_ai.algorithms.trading_agent import QuantumTradingAgent
from quantum_ai.utils.data_loader import load_market_data

def main():
    print("🚀 QuantumFinanceAI starting...")
    market_data = load_market_data("data/market_data.csv")
    agent = QuantumTradingAgent()
    decision = agent.make_trade_decision(market_data)
    print(f"Trade Decision: {decision}")

if __name__ == "__main__":
    main()
