import os
import sys


def read_number(name, default, cast):
    """Читає число зі змінної середовища або бере значення за замовчуванням."""
    raw = os.getenv(name, default)
    try:
        return cast(raw)
    except ValueError:
        sys.exit(f"Помилка: змінна {name} має бути числом, а отримано '{raw}'")


def money(value):
    """Форматує суму: 112976.4 -> 112 976.40"""
    return f"{value:,.2f}".replace(",", " ")


def monthly_payment(amount, annual_rate, months):
    """Щомісячний платіж за формулою ануїтета."""
    r = annual_rate / 12 / 100
    if r == 0:
        return amount / months
    return amount * r / (1 - (1 + r) ** -months)


def main():
    amount = read_number("AMOUNT", "100000", float)
    rate = read_number("RATE", "12", float)
    months = read_number("MONTHS", "24", int)

    if amount <= 0 or months <= 0 or rate < 0:
        sys.exit("Помилка: сума і термін мають бути більше нуля, ставка не може бути від'ємною")

    payment = round(monthly_payment(amount, rate, months), 2)
    total = payment * months
    overpay = total - amount

    print("=== Калькулятор кредиту ===")
    print(f"{'Сума кредиту:':<22}{money(amount)}")
    print(f"{'Ставка:':<22}{rate}% річних")
    print(f"{'Термін:':<22}{months} міс.")
    print("-" * 32)
    print(f"{'Щомісячний платіж:':<22}{money(payment)}")
    print(f"{'Загальна сума виплат:':<22}{money(total)}")
    print(f"{'Переплата:':<22}{money(overpay)}")


if __name__ == "__main__":
    main()
