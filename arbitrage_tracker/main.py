from arbitrage import BookmakerAccount, Bet, ArbitrageOpportunity
from json_data import save_data, load_data

def main():
    accounts, arbs = load_data()

    while True:
        choice = input("\n1. Add Bookie | 2. Add Arb | 3. Settle Bet | 4. View & Save/Exit: ").strip()
        try:
            if choice == "1":
                acc_id = input("ID: ").strip().upper()
                accounts[acc_id] = BookmakerAccount(acc_id, input("Bookie: "), float(input("Balance: ")))
            elif choice == "2":
                arb_id, match = input("Arb ID: ").strip().upper(), input("Match: ")
                arb = ArbitrageOpportunity(arb_id, match)
                for i in (1, 2):
                    acc_id = input(f"Leg {i} Account ID: ").strip().upper()
                    bet = Bet(input(f"Leg {i} Bet ID: ").strip().upper(), match, float(input("Stake: ")), float(input("Odds: ")), acc_id)
                    arb.add_leg(accounts[acc_id], bet)
                arbs[arb_id] = arb
            elif choice == "3":
                acc = accounts[input("Account ID: ").strip().upper()]
                bet_id = input("Bet ID: ").strip().upper()
                for bet in acc.bets:
                    if bet.bet_id == bet_id:
                        bet.status = input("Status (WON/LOST): ").strip().upper()
                        if bet.status == "WON":
                            acc.deposit(bet.potential_payout())
                        break
            elif choice == "4":
                for acc in accounts.values():
                    print(acc)
                for arb in arbs.values():
                    print(arb)
                save_data(accounts, arbs)
                break
        except (ValueError, KeyError) as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
