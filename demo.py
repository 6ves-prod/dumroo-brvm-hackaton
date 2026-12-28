"""Show the decision of one evening. Use: python demo.py 2018-02-19"""
import sys

import config
from step1_data.market_data import load_data
from step3_factors.factors import CANDIDATES, all_measures, all_votes
from step4_decision import engine

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data = load_data(sys.argv[1])
    if str(data.index[-1].date()) != sys.argv[1]:
        sys.exit(f"No session on {sys.argv[1]}. The last one before it is {data.index[-1].date()}.")
    day, close = data.index[-1], data["close"].iloc[-1]
    votes = all_votes(data)[config.FACTORS].iloc[-1].to_dict()
    measures = all_measures(data).iloc[-1]
    distance = engine.stop_distance(data["close"]).iloc[-1]
    size = engine.position_size(config.CAPITAL, close, distance, engine.usual_volume(data["volume"]).iloc[-1])
    action, _ = engine.decide(votes, False, close, 0)

    print(f"Evening of {day.date()}, close {close:.0f} FCFA")
    for name, value in votes.items():
        print(f"  {name:16} vote {int(value):>2}   measure {measures[name]:>7.3f}   {CANDIDATES[name].__doc__.splitlines()[0]}")
    print(f"  score {sum(votes.values()) / len(votes):+.1f}  (buy from {config.BUY_SCORE:+.1f}, sell from {config.SELL_SCORE:+.1f})")
    print(f"Decision without shares: {action}")
    if action == "buy":
        print(f"  {size} shares for about {size * close:,.0f} FCFA, out of {config.CAPITAL:,}")
        print(f"  stop near {close * (1 - distance):.0f} FCFA, {distance:.1%} below the price")
        print(f"  planned loss at the stop, costs included: {config.RISK_PER_TRADE:.1%} of the capital")
