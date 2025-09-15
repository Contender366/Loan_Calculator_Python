import math
import argparse
import sys

def parse_arguments():
    """Parses and returns command-line arguments."""
    parser = argparse.ArgumentParser(description="Loan Calculator")

    parser.add_argument('--type', help="Type of payment: 'diff' or 'annuity'")
    parser.add_argument('--principal', type=float, help="Loan principal")
    parser.add_argument('--payment', type=float, help="Monthly payment amount")
    parser.add_argument('--periods', type=int, help="Number of months needed to repay the loan")
    parser.add_argument('--interest', type=float, help="Annual interest rate (percentage)")

    args = parser.parse_args()
    return vars(args)

def validate_args(args):
    """
    Validates argument combinations and values.
    Exits the program if parameters are incorrect.
    """
    if args['type'] not in ['diff', 'annuity']:
        return False

    if args['interest'] is None or args['interest'] < 0:
        return False

    # Negative value check for all numerical parameters (if provided)
    for key in ['principal', 'payment', 'periods']:
        value = args.get(key)
        if value is not None and value < 0:
            return False

    # 'diff' mode doesn't support the 'payment' argument
    if args['type'] == 'diff' and args['payment'] is not None:
        return False

    # At least one parameter must be missing to calculate it
    if args['type'] == 'annuity':
        provided = sum(arg is not None for arg in [args['principal'], args['payment'], args['periods']])
        if provided < 2:
            return False

    return True

def calculate_diff_payments(principal, periods, monthly_rate):
    """Calculates and prints differentiated monthly payments."""
    total_payment = 0
    for month in range(1, periods + 1):
        payment = math.ceil(
            principal / periods + monthly_rate * (principal - (principal * (month - 1)) / periods)
        )
        total_payment += payment
        print(f"Month {month}: payment is {payment}")
    overpayment = total_payment - principal
    print(f"Overpayment = {overpayment}")

def calculate_annuity(args, monthly_rate):
    """Calculates and prints annuity-related values based on missing parameter."""

    P = args['principal']
    A = args['payment']
    n = args['periods']

    if A is None:
        # Calculate annuity payment
        A = math.ceil(P * monthly_rate * (1 + monthly_rate) ** n / ((1 + monthly_rate) ** n - 1))
        print(f"Your monthly payment = {A}!")
        print(f"Overpayment = {A * n - P}")

    elif n is None:
        # Calculate number of periods
        n = math.ceil(math.log(A / (A - monthly_rate * P), 1 + monthly_rate))
        years = n // 12
        months = n % 12

        time_str = []
        if years > 0:
            time_str.append(f"{years} year{'s' if years > 1 else ''}")
        if months > 0:
            time_str.append(f"{months} month{'s' if months > 1 else ''}")

        print(f"It will take {' and '.join(time_str)} to repay this loan!")
        print(f"Overpayment = {A * n - P}")

    elif P is None:
        # Calculate principal
        P = A / (monthly_rate * (1 + monthly_rate) ** n / ((1 + monthly_rate) ** n - 1))
        P = math.floor(P)
        print(f"Your loan principal = {P}!")
        print(f"Overpayment = {A * n - P}")

def main():
    args = parse_arguments()

    if not validate_args(args):
        print("Incorrect parameters")
        sys.exit()

    # Convert annual interest rate to monthly decimal
    i = args['interest'] / (12 * 100)

    if args['type'] == 'diff':
        calculate_diff_payments(args['principal'], args['periods'], i)
    elif args['type'] == 'annuity':
        calculate_annuity(args, i)

if __name__ == '__main__':
    main()

