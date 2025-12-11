from typing import NamedTuple

from format_currency import format_currency
from pyinputplus import inputChoice, inputFloat


class CalculateFinancesResult(NamedTuple):
    yearly_salary: float
    monthly_tax: float
    yearly_tax: float
    monthly_net_income: float
    yearly_net_income: float


MONTHS_IN_YEAR = 12


def calculate_finances(
    monthly_income: float, tax_rate: float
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
    currency_code: str,
    finances: CalculateFinancesResult,
) -> None:
    print(
        f"Monthly income: {format_currency(monthly_income, currency_code=currency_code)}"
    )
    print(f"Tax rate: {tax_rate:,.0f}%")
    print(
        f"Monthly tax: {format_currency(finances.monthly_tax, currency_code=currency_code)}"
    )
    print(
        f"Monthly net income: {format_currency(finances.monthly_net_income, currency_code=currency_code)}"
    )
    print(
        f"Yearly salary: {format_currency(finances.yearly_salary, currency_code=currency_code)}"
    )
    print(
        f"Yearly tax paid: {format_currency(finances.yearly_tax, currency_code=currency_code)}"
    )
    print(
        f"Yearly net income: {format_currency(finances.yearly_net_income, currency_code=currency_code)}"
    )


CURRENCY_CODES = ["USD", "EUR", "JPY"]


def main() -> None:
    # Gether user input
    currency_code = inputChoice(
        CURRENCY_CODES, prompt=f"Select your currency ({', '.join(CURRENCY_CODES)}): "
    )
    monthly_income = inputFloat("Enter your monthly income: ", greaterThan=0)
    tax_rate = inputFloat("Enter your tax rate (%): ", greaterThan=0)

    print()

    # Calculate finances
    finances = calculate_finances(monthly_income, tax_rate)
    # Print finances
    print_finances(
        monthly_income, tax_rate, currency_code=currency_code, finances=finances
    )


if __name__ == "__main__":
    main()
