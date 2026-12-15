from arbitrage.bet import Bet
from arbitrage.bookmaker_account import BookmakerAccount
from arbitrage.arbitrageopportunity import ArbitrageOpportunity

pinnacle = BookmakerAccount("ACC01", "Pinnacle", balance=1000.0, max_limit=5000.0)
betika = BookmakerAccount("ACC02", "Betika", balance=1000.0, max_limit=3000.0)

bet1 = Bet("B001", "Arsenal vs Chelsea", stake=476.19, odds=2.10, bookmaker_id="ACC01")
bet2 = Bet("B002", "Arsenal vs Chelsea", stake=487.80, odds=2.05, bookmaker_id="ACC02")

arb = ArbitrageOpportunity("ARB01", "Arsenal vs Chelsea")
arb.add_leg(pinnacle, bet1)
arb.add_leg(betika, bet2)