
from arbitrage.bet import Bet
from arbitrage.bookmaker_account import BookmakerAccount


class ArbitrageOpportunity:
    ...




class ArbitrageOpportunity:
    def __init__(self, arb_id: str, match: str):
        self._arb_id = arb_id
        self._match = match
        self._legs = []

    def add_leg(self, account: BookmakerAccount, bet: Bet):
        if bet.match != self._match:
            raise ValueError("Bet match does not match arbitrage event.")
        if bet.bookmaker_id != account.account_id:
            raise ValueError("Bet bookmaker_id does not match account.")
        
        account.add_bet(bet)
        self._legs.append((account, bet))

    @property
    def total_stake(self) -> float:
        return round(sum(bet.stake for _, bet in self._legs), 2)

    @property
    def guaranteed_profit(self) -> float:
        if len(self._legs) < 2:
            return 0.0
        lowest_payout = min(bet.potential_payout() for _, bet in self._legs)
        return round(lowest_payout - self.total_stake, 2)

    def __str__(self) -> str:
        books = ", ".join(acc.name for acc, _ in self._legs)
        return f"[{self._arb_id}] {self._match} ({books}) | Stake: ${self.total_stake:.2f} | Profit: ${self.guaranteed_profit:.2f}"
