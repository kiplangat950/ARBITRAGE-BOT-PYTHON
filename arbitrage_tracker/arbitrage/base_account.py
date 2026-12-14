class BaseAccount:
    

    def __init__(self, account_id: str, name: str, balance: float = 0.0):
        self._account_id = account_id
        self._name = name
        self._balance = 0.0
        self.balance = balance

    @property
    def account_id(self) -> str:
        return self._account_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value or not value.strip():
            raise ValueError("Account name cannot be empty.")
        self._name = value.strip()

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, amount: float):
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = round(float(amount), 2)

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self._balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount

    def __str__(self) -> str:
        return f"[{self._account_id}] {self._name} - Balance: ${self._balance:.2f}"
