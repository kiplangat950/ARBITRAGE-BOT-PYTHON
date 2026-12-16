class Bet:
    

    def __init__(self, bet_id: str, match: str, stake: float, odds: float, bookmaker_id: str):
        self._bet_id = bet_id
        self._match = match
        self._bookmaker_id = bookmaker_id
        self._status = "PENDING"

        self.stake = stake
        self.odds = odds

    @property
    def bet_id(self) -> str:
        return self._bet_id

    @property
    def match(self) -> str:
        return self._match

    @property
    def bookmaker_id(self) -> str:
        return self._bookmaker_id

    @property
    def stake(self) -> float:
        return self._stake

    @stake.setter
    def stake(self, value: float):
        if value <= 0:
            raise ValueError("Stake must be greater than 0.")
        self._stake = round(float(value), 2)

    @property
    def odds(self) -> float:
        return self._odds

    @odds.setter
    def odds(self, value: float):
        if value < 1.01:
            raise ValueError("Decimal odds must be at least 1.01.")
        self._odds = round(float(value), 2)

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, new_status: str):
        valid = {"PENDING", "WON", "LOST"}
        if new_status.upper() not in valid:
            raise ValueError(f"Status must be one of {valid}.")
        self._status = new_status.upper()

    def potential_payout(self) -> float:
        return round(self._stake * self._odds, 2)

    def __str__(self) -> str:
        return f"[{self._bet_id}] {self._match} | ${self._stake} @ {self._odds} ({self._status})"
