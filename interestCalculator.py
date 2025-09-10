from datetime import datetime, timedelta

# ANZ Growth Saver Interest Calculator (Daily Compounding Version)

# Annual interest rates (percent)
BASE_INTEREST = 0.05   # 0.05% p.a.
BONUS_INTEREST = 4.20  # 4.20% p.a.

# Convert to decimals
annual_rate_base = BASE_INTEREST / 100
annual_rate_bonus = BONUS_INTEREST / 100

# Month names
MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

# --------------------------------------
# Core Functions
# --------------------------------------

def monthly_interest(amount, with_bonus=True):
    """Calculate interest for 30 days (1 month)."""
    if with_bonus:
        annual_rate_total = annual_rate_base + annual_rate_bonus
    else:
        annual_rate_total = annual_rate_base

    daily_rate = annual_rate_total / 365
    return amount * daily_rate * 30


def yearly_interest_with_growth(amount, monthly_growth=100):
    """
    Calculate yearly interest with monthly growth.
    If growth < $100, bonus is removed (only base interest applied).
    """
    balance = amount
    total_interest = 0.0
    breakdown = []

    for i, month in enumerate(MONTH_NAMES):
        # Determine if bonus applies
        if monthly_growth >= 100:
            annual_rate_total = annual_rate_base + annual_rate_bonus
        else:
            annual_rate_total = annual_rate_base

        daily_rate = annual_rate_total / 365
        interest = balance * daily_rate * 30
        total_interest += interest
        end_balance = balance + interest
        breakdown.append((month, balance, interest, end_balance))

        # add growth for next month
        balance += monthly_growth

    return total_interest, balance, breakdown


def daily_balance_tracking():
    """
    Let the user input balances with start and end dates (dd/mm).
    Calculates interest with daily compounding.
    """
    total_interest = 0.0
    balance_events = []

    print("\nEnter balances with start and end dates in dd/mm format.")
    print("Type 'done' when finished.\n")

    while True:
        balance_input = input("Balance (AUD) or 'done': ").strip().lower()
        if balance_input == "done":
            break

        try:
            deposit_amount = float(balance_input)
            start_date_input = input("Start date (dd/mm): ").strip()
            end_date_input = input("End date (dd/mm): ").strip()

            # Convert to datetime objects (year is arbitrary, use 2025)
            start_date = datetime.strptime(start_date_input + "/2025", "%d/%m/%Y")
            end_date = datetime.strptime(end_date_input + "/2025", "%d/%m/%Y")

            if end_date < start_date:
                print("End date cannot be before start date. Try again.\n")
                continue

            balance_events.append((deposit_amount, start_date, end_date))

        except ValueError:
            print("Invalid input! Make sure to use numbers and dd/mm format.\n")

    # Sort events by start date
    balance_events.sort(key=lambda x: x[1])

    # Determine the earliest start date and latest end date
    if not balance_events:
        print("No deposits entered.")
        return 0.0

    current_date = min(event[1] for event in balance_events)
    final_date = max(event[2] for event in balance_events)
    current_balance = 0.0

    print("\nCalculating daily compounding interest...")

    while current_date <= final_date:
        # Add balances for deposits starting today
        for deposit_amount, start, end in balance_events:
            if start == current_date:
                current_balance += deposit_amount
                print(f"{current_date.strftime('%d/%m')}: Deposit ${deposit_amount:.2f}, New Balance ${current_balance:.2f}")

        # Determine daily rate
        daily_rate = (annual_rate_base + annual_rate_bonus) / 365

        # Add interest for today
        interest_today = current_balance * daily_rate
        current_balance += interest_today
        total_interest += interest_today

        current_date += timedelta(days=1)

    print(f"\nTotal interest earned with daily compounding: ${total_interest:.2f}")
    print(f"Final balance including interest: ${current_balance:,.2f}")
    return total_interest


# --------------------------------------
# Menu System
# --------------------------------------

def main():
    while True:
        print("\nANZ Growth Saver Interest Calculator")
        print("===================================")
        print("1. Calculate interest for 30 days (full rate applied)")
        print("2. Calculate interest for 1 year with custom monthly growth")
        print("3. Daily balance tracking (enter balances with dates, daily compounding)")
        print("4. Exit")
        print("===================================")

        choice = input("Choose an option (1/2/3/4): ").strip()

        if choice == "4":
            print("Exiting program. Goodbye!")
            break

        try:
            amount = float(input("\nEnter your starting balance (AUD): "))

            if choice == "1":
                interest = monthly_interest(amount, with_bonus=True)
                final_balance = amount + interest
                print(f"\n30-day Interest (base + bonus applied): ${interest:.2f}")
                print(f"Final Balance after 30 days: ${final_balance:,.2f}")

            elif choice == "2":
                growth = float(input("Enter monthly growth amount (AUD): "))

                interest, final_balance, breakdown = yearly_interest_with_growth(amount, growth)

                if growth >= 100:
                    note = "Bonus applied (growth ≥ $100/month)"
                else:
                    note = "Bonus NOT applied (growth < $100/month, base only)"

                print(f"\n1-year Interest ({note}): ${interest:.2f}")
                print(f"Final Balance after growth: ${final_balance:,.2f}")

                print("\n--- Yearly Breakdown ---")
                print("Month       | Starting Balance | Interest | Ending Balance")
                print("-----------------------------------------------------------")
                for month, start, intr, end in breakdown:
                    print(f"{month:<11} | ${start:>16,.2f} | ${intr:>8.2f} | ${end:>14,.2f}")

            elif choice == "3":
                interest = daily_balance_tracking()
                print(f"\nTotal Interest from daily balances: ${interest:.2f}")

            else:
                print("Invalid option. Please choose 1, 2, 3, or 4.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# Run the program
if __name__ == "__main__":
    main()
