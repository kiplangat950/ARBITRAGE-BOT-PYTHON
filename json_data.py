import json
from pathlib import Path
from arbitrage import BookmakerAccount, Bet, ArbitrageOpportunity

DEFAULT_FILE = Path(__file__).parent / "data" / "arbitrage_data.json"


def save_data(accounts: dict[str, BookmakerAccount], arbs: dict[str, ArbitrageOpportunity], filepath: Path = DEFAULT_FILE):
    filepath.parent.mkdir(parents=True, exist_ok=True)

    serialized_accounts = []
    serialized_bets = []

    for acc in accounts.values():
        serialized_accounts.append({
            "account_id": acc.account_id,
            "name": acc.name,
            "balance": acc.balance,
            "max_limit": acc.max_limit,
        })
        for bet in acc.bets:
            serialized_bets.append({
                "bet_id": bet.bet_id,
                "match": bet.match,
                "stake": bet.stake,
                "odds": bet.odds,
                "bookmaker_id": bet.bookmaker_id,
                "status": bet.status,
            })

    serialized_arbs = []
    for arb in arbs.values():
        serialized_arbs.append({
            "arb_id": arb._arb_id,
            "match": arb._match,
            "legs": [
                {"account_id": acc.account_id, "bet_id": bet.bet_id}
                for acc, bet in arb._legs
            ],
        })

    payload = {
        "accounts": serialized_accounts,
        "bets": serialized_bets,
        "arbitrage_opportunities": serialized_arbs,
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def load_data(filepath: Path = DEFAULT_FILE) -> tuple[dict[str, BookmakerAccount], dict[str, ArbitrageOpportunity]]:
    if not filepath.exists():
        return {}, {}

    with open(filepath, "r", encoding="utf-8") as f:
        payload = json.load(f)

    accounts: dict[str, BookmakerAccount] = {}
    for acc_data in payload.get("accounts", []):
        acc = BookmakerAccount(
            account_id=acc_data["account_id"],
            name=acc_data["name"],
            balance=acc_data["balance"],
            max_limit=acc_data["max_limit"],
        )
        accounts[acc.account_id] = acc

    bets_by_id: dict[str, Bet] = {}
    for bet_data in payload.get("bets", []):
        bet = Bet(
            bet_id=bet_data["bet_id"],
            match=bet_data["match"],
            stake=bet_data["stake"],
            odds=bet_data["odds"],
            bookmaker_id=bet_data["bookmaker_id"],
        )
        bet.status = bet_data["status"]
        bets_by_id[bet.bet_id] = bet

        if bet.bookmaker_id in accounts:
            accounts[bet.bookmaker_id]._bets.append(bet)

    arbs: dict[str, ArbitrageOpportunity] = {}
    for arb_data in payload.get("arbitrage_opportunities", []):
        arb = ArbitrageOpportunity(
            arb_id=arb_data["arb_id"],
            match=arb_data["match"],
        )
        
        for leg in arb_data.get("legs", []):
            acc = accounts.get(leg["account_id"])
            bet = bets_by_id.get(leg["bet_id"])
            if acc and bet:
                arb._legs.append((acc, bet))
        arbs[arb._arb_id] = arb

    return accounts, arbs
