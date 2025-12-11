from typing import NamedTuple

MONTHS_IN_YEAR = 12


class CalculateFinancesResult(NamedTuple):
    yearly_salary: float
    monthly_tax: float
    yearly_tax: float
    monthly_net_income: float
    yearly_net_income: float


def calculate_finances(
    monthly_income: float, tax_rate: float, currency: str
) -> CalculateFinancesResult:
    yearly_salary = monthly_income * MONTHS_IN_YEAR
    monthly_tax = monthly_income * (tax_rate / 100)
    yearly_tax = monthly_tax * MONTHS_IN_YEAR
    monthly_net_income = monthly_income - monthly_tax
    yearly_net_income = yearly_salary - yearly_tax

    return CalculateFinancesResult(
        yearly_salary, monthly_tax, yearly_tax, monthly_net_income, yearly_net_income
    )


def print_finances(
    monthly_income: float,
    tax_rate: float,
    currency: str,
    finances: CalculateFinancesResult,
) -> None:
    print("--------------------------------")
    print(f"Monthly income: {currency}{monthly_income:,.2f}")
    print(f"Tax rate: {tax_rate:,.0f}%")
    print(f"Monthly tax: {currency}{finances.monthly_tax:,.2f}")
    print(f"Monthly net income: {currency}{finances.monthly_net_income:,.2f}")
    print(f"Yearly salary: {currency}{finances.yearly_salary:,.2f}")
    print(f"Yearly tax paid: {currency}{finances.yearly_tax:,.2f}")
    print(f"Yearly net income: {currency}{finances.yearly_net_income:,.2f}")
    print("--------------------------------")


def main() -> None:
    # Gether user input
    monthly_income = float(input("Enter your monthly income: "))
    tax_rate = float(input("Enter your tax rate (%): "))
    currency = "KR"

    # Calculate finances
    finances = calculate_finances(monthly_income, tax_rate, currency=currency)
    # Print finances
    print_finances(monthly_income, tax_rate, currency=currency, finances=finances)


if __name__ == "__main__":
    main()
