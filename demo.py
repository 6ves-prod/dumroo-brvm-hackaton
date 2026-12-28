"""Show the decision of one evening. Use: python demo.py 2019-02-19"""
import sys

import config
from step1_data.market_data import load_data
from step3_factors.factors import CANDIDATES, all_measures, all_votes
from step4_decision import engine
from step4_decision.tree import classify

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data = load_data(sys.argv[1])
    if str(data.index[-1].date()) != sys.argv[1]:
        sys.exit(f"No session on {sys.argv[1]}. The last one before it is {data.index[-1].date()}.")
    if sys.argv[1] < config.FIRST_TREE_DAY:
        sys.exit(f"The tree starts on {config.FIRST_TREE_DAY}: earlier, there are too few days to learn from.")
    close = data["close"].iloc[-1]
    measures, votes = all_measures(data).iloc[-1], all_votes(data)[config.FACTORS].iloc[-1].to_dict()
    answer = classify(data, sys.argv[1]).iloc[-1]
    distance = engine.stop_distance(data["close"]).iloc[-1]
    size = engine.position_size(config.CAPITAL, close, distance, engine.usual_volume(data["volume"]).iloc[-1])

    print(f"Evening of {sys.argv[1]}, close {close:.0f} FCFA")
    for name in config.FACTORS:
        print(f"  {name:16} {measures[name]:>7.3f}   {CANDIDATES[name].__doc__.splitlines()[0]}")
    print(f"Tree: {answer['signal']}, because {answer['reason']}")
    if answer["signal"] == "buy":
        print(f"  {size} shares for about {size * close:,.0f} FCFA, out of {config.CAPITAL:,}")
        print(f"  stop near {close * (1 - distance):.0f} FCFA, {distance:.1%} below the price")
        print(f"  planned loss at the stop, costs included: {config.RISK_PER_TRADE:.1%} of the capital")
    print(f"Vote, for comparison: {engine.decide(votes, False, close, 0)[0]}, score {sum(votes.values()) / len(votes):+.1f}")
