from arbitrage.bet import Bet
from arbitrage.bookmaker_account import BookmakerAccount
from arbitrage.arbitrageopportunity import ArbitrageOpportunity

pinnacle = BookmakerAccount("ACC01", "Pinnacle", balance=320.0, max_limit=5000.0)
sbobet = BookmakerAccount("ACC02", "SBOBET", balance=315.0, max_limit=3000.0)

bet1 = Bet("B001", "Arsenal vs Chelsea", stake=133, odds=2.240, bookmaker_id="ACC01")
bet2 = Bet("B002", "Arsenal vs Chelsea", stake=125, odds=2.05, bookmaker_id="ACC02")

arb1 = ArbitrageOpportunity("ARB01", "Arsenal vs Chelsea")
arb1.add_leg(pinnacle, bet1)
arb1.add_leg(sbobet, bet2)

bet3 = Bet("B003", "Kenya vs DRC", stake=100, odds=2.15, bookmaker_id="ACC01")
bet4 = Bet("B004", "Kenya vs DRC", stake=105, odds=2.05, bookmaker_id="ACC02")

arb2 = ArbitrageOpportunity("ARB02", "Kenya vs DRC")
arb2.add_leg(pinnacle, bet3)
arb2.add_leg(sbobet, bet4)

print("ACCOUNTS AFTER BETS")
print(pinnacle)
print(sbobet)

print("\nARBITRAGE SUMMARY")
print(arb1)
print(arb2)

print("\nTesting all rules")
try:
    bad_bet = Bet("B005", "Arsenal vs Chelsea", stake=-50, odds=2.0, bookmaker_id="ACC01")
except ValueError as e:
    print(f"Caught invalid stake: {e}")

try:
    over_limit_bet = Bet("B006", "Arsenal vs Chelsea", stake=4000, odds=2.0, bookmaker_id="ACC02")
    sbobet.add_bet(over_limit_bet)
except ValueError as e:
    print(f"Caught limit error: {e}")
