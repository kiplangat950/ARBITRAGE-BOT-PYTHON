from arbitrage.base_account import BaseAccount


class BookmakerAccount(BaseAccount):
    """Child class representing a sportsbook account (One-to-Many with Bet)."""

    def __init__(self, account_id: str, name: str, balance: float = 0.0, max_limit: float = 5000.0):
        super().__init__(account_id, name, balance)
        self._max_limit = max_limit
        self._bets = []

    @property
    def max_limit(self) -> float:
        return self._max_limit

    @property
    def bets(self) -> list:
        return self._bets

    def add_bet(self, bet):
        if bet.stake > self._max_limit:
            raise ValueError(f"Stake exceeds bookmaker limit of ${self._max_limit:.2f}.")
        self.withdraw(bet.stake)
        self._bets.append(bet)

    def __str__(self) -> str:
        return f"{super().__str__()} | Limit: ${self._max_limit:.2f} | Bets: {len(self._bets)}"
