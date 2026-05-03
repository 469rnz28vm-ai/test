import unittest
from main import Customer, MenuItem, NotEnoughMoneyError


class TestRestaurantSystem(unittest.TestCase):

    def test_calculate_total(self):
        pizza = MenuItem("Pizza", 30, 5)
        burger = MenuItem("Burger", 20, 3)

        customer = Customer("Ali", 100)
        order = customer.make_order([pizza, burger])

        self.assertEqual(order.total_price, 50)

    def test_successful_payment(self):
        pizza = MenuItem("Pizza", 30, 5)

        customer = Customer("Ali", 100)
        order = customer.make_order([pizza])

        result = customer.pay(order)

        self.assertEqual(result, True)
        self.assertEqual(customer.money, 70)

    def test_not_enough_money_error(self):
        pizza = MenuItem("Pizza", 30, 5)

        customer = Customer("Ali", 10)
        order = customer.make_order([pizza])

        with self.assertRaises(NotEnoughMoneyError):
            customer.pay(order)


if __name__ == "__main__":
    unittest.main()