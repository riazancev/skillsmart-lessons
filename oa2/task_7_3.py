import unittest

from task_7 import CardPayment, InvoicePayment, Payment, pay


class Task7Tests(unittest.TestCase):
    def test_parent_take_zero(self) -> None:
        self.assertEqual(Payment().take(0), "оплата")

    def test_card_overrides_take(self) -> None:
        self.assertEqual(CardPayment().take(0), "карта 0")

    def test_invoice_negative_amount(self) -> None:
        self.assertEqual(InvoicePayment().take(-15), "счет -15")

    def test_pay_binds_card_at_runtime(self) -> None:
        payment: Payment = CardPayment()
        self.assertIsInstance(payment, Payment)
        self.assertEqual(pay(payment, 100), "карта 100")

    def test_pay_binds_invoice_at_runtime(self) -> None:
        payment: Payment = InvoicePayment()
        self.assertEqual(pay(payment, 250), "счет 250")


if __name__ == "__main__":
    unittest.main()
