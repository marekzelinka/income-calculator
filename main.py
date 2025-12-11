from typing import NamedTuple

from format_currency import format_currency


class CalculateFinancesResult(NamedTuple):
    yearly_salary: float
    monthly_tax: float
    yearly_tax: float
    monthly_net_income: float
    yearly_net_income: float


MONTHS_IN_YEAR = 12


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
    print(f"Monthly income: {format_currency(monthly_income, currency_code=currency)}")
    print(f"Tax rate: {tax_rate:,.0f}%")
    print(
        f"Monthly tax: {format_currency(finances.monthly_tax, currency_code=currency)}"
    )
    print(
        f"Monthly net income: {format_currency(finances.monthly_net_income, currency_code=currency)}"
    )
    print(
        f"Yearly salary: {format_currency(finances.yearly_salary, currency_code=currency)}"
    )
    print(
        f"Yearly tax paid: {format_currency(finances.yearly_tax, currency_code=currency)}"
    )
    print(
        f"Yearly net income: {format_currency(finances.yearly_net_income, currency_code=currency)}"
    )


def main() -> None:
    # Gether user input
    monthly_income = float(input("Enter your monthly income: "))
    tax_rate = float(input("Enter your tax rate (%): "))
    currency = "USD"

    print()

    # Calculate finances
    finances = calculate_finances(monthly_income, tax_rate, currency=currency)
    # Print finances
    print_finances(monthly_income, tax_rate, currency=currency, finances=finances)


if __name__ == "__main__":
    main()
