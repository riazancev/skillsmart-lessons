# Задание 7. Динамическое связывание.


class Payment:
    # Общий случай оплаты. Какой take вызовется, зависит от объекта.

    def checkout(self, amount: int) -> str:
        # Здесь тип ещё Payment, метод выберется во время работы.
        return self.take(amount)

    def take(self, amount: int) -> str:
        return "оплата"


class CardPayment(Payment):
    def take(self, amount: int) -> str:
        return f"карта {amount}"


class InvoicePayment(Payment):
    def take(self, amount: int) -> str:
        return f"счет {amount}"


def pay(payment: Payment, amount: int) -> str:
    # Переменная типа Payment, а объект может быть картой или счетом.
    return payment.checkout(amount)


