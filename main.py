from arbitrage import BookmakerAccount, Bet, ArbitrageOpportunity
from json_data import save_data, load_data


def print_many_to_many_lists(accounts: dict, arbs: dict):
    print("\n -> BOOKMAKERS ")
    if not arbs:
        print("- None")
    for arb in arbs.values():
        bookies = [f"{acc.name} (${bet.stake:.2f} @ {bet.odds})" for acc, bet in arb._legs]
        print(f"- [{arb._arb_id}] {arb._match}: {', '.join(bookies)}")

    print("\n-> ARBITRAGE OPPORTUNITIES ")
    if not accounts:
        print("- None")
    for acc in accounts.values():
        matches = [
            f"{arb._match} [{arb._arb_id}] (${bet.stake:.2f})"
            for arb in arbs.values()
            for leg_acc, bet in arb._legs
            if leg_acc.account_id == acc.account_id
        ]
        print(f"- [{acc.account_id}] {acc.name}: {', '.join(matches) if matches else 'None'}")


def main():
    accounts, arbs = load_data()
    print(f"Loaded {len(accounts)} account(s) and {len(arbs)} arbitrage opportunity(s).")

    while True:
        print("\n ARBITRAGE SCANNER ")
        choice = input("1. Add Bookie | 2. Scan Arb | 3. Update Odds/Deposit | 4. View & Save/Exit: ").strip()

        try:
            if choice == "1":
                acc_id = input("Account ID: ").strip().upper()
                accounts[acc_id] = BookmakerAccount(acc_id, input("Bookie Name: "), float(input("Balance ($): ")))
                print(f"Saved -> {accounts[acc_id]}")

            elif choice == "2":
                arb_id = input("Arb ID: ").strip().upper()
                match = input("Match: ").strip()
                arb = ArbitrageOpportunity(arb_id, match)

                for i in (1, 2):
                    acc_id = input(f"Leg {i} Account ID: ").strip().upper()
                    bet = Bet(
                        input(f"Leg {i} Bet ID: ").strip().upper(),
                        match,
                        float(input(f"Leg {i} Stake ($): ")),
                        float(input(f"Leg {i} Odds: ")),
                        acc_id
                    )
                    arb.add_leg(accounts[acc_id], bet)

                arbs[arb_id] = arb
                print(f"Scanned -> {arb}")

            elif choice == "3":
                sub = input("Update (D)eposit or (O)dds: ").strip().upper()
                acc = accounts[input("Account ID: ").strip().upper()]

                if sub == "D":
                    acc.deposit(float(input("Deposit Amount ($): ")))
                    print(f"Updated -> {acc}")
                elif sub == "O":
                    bet_id = input("Bet ID: ").strip().upper()
                    for bet in acc.bets:
                        if bet.bet_id == bet_id:
                            bet.odds = float(input("New Decimal Odds: "))
                            print(f"Updated -> {bet}")
                            break
                    else:
                        raise ValueError("Bet ID not found.")
                else:
                    raise ValueError("Enter D or O.")

            elif choice == "4":
                print("\n--- BOOKMAKER ACCOUNTS ---")
                for acc in accounts.values():
                    print(acc)
                    for bet in acc.bets:
                        print(f"   -> {bet} (Payout: ${bet.potential_payout():.2f})")

                print("\n ARBITRAGE OPPORTUNITIES ")
                total_profit = 0.0
                for arb in arbs.values():
                    print(arb)
                    total_profit += arb.guaranteed_profit

                print_many_to_many_lists(accounts, arbs)

                print(f"\nTotal Arbitrage Profit: ${total_profit:.2f}")
                save_data(accounts, arbs)
                print("All changes saved to JSON. Goodbye")
                break

            else:
                print("Invalid choice. Enter 1, 2, 3, or 4.")

        except (ValueError, KeyError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
