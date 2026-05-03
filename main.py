import logging


logging.basicConfig(
    filename="restaurant.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


class NotEnoughMoneyError(Exception):
    pass


class EmptyOrderError(Exception):
    pass


def log_method(function):
    def wrapper(*args, **kwargs):
        logging.info(f"Function name: {function.__name__}")
        logging.info(f"Arguments: args={args}, kwargs={kwargs}")

        result = function(*args, **kwargs)

        logging.info(f"Result: {result}")
        return result

    return wrapper


class MenuItem:
    def __init__(self, name, price, cooking_time):
        self.name = name
        self.price = price
        self.cooking_time = cooking_time


class Order:
    def __init__(self, items):
        if len(items) == 0:
            raise EmptyOrderError("Order cannot be empty")

        self.items = items
        self.total_price = self.calculate_total()
        self.status = "NEW"

        logging.info("Order created")

    def calculate_total(self):
        total = 0

        for item in self.items:
            total += item.price

        return total

    def update_status(self, new_status):
        self.status = new_status
        logging.info(f"Order status changed to {new_status}")


class Customer:
    def __init__(self, name, money):
        self.name = name
        self.money = money

    def make_order(self, menu_items):
        order = Order(menu_items)
        return order

    @log_method
    def pay(self, order):
        if self.money < order.total_price:
            raise NotEnoughMoneyError("Not enough money to pay for the order")

        self.money -= order.total_price
        logging.info(f"{self.name} paid {order.total_price}")

        return True


class Restaurant:
    def __init__(self, menu):
        self.menu = menu
        self.orders = []
        self.balance = 0

    def add_order(self, order):
        self.orders.append(order)
        logging.info("Order added to restaurant")

    @log_method
    def process_order(self, order):
        order.update_status("COOKING")
        logging.info("Order is cooking")

        order.update_status("READY")
        logging.info("Order is ready")

        return order.status

    def serve_order(self, order):
        if order.status == "READY":
            logging.info("Order served")
            return True

        return False


if __name__ == "__main__":
    try:
        pizza = MenuItem("Pizza", 30, 5)
        burger = MenuItem("Burger", 20, 3)

        restaurant = Restaurant([pizza, burger])

        customer = Customer("Ali", 50)

        order = customer.make_order([pizza, burger])

        restaurant.add_order(order)
        restaurant.process_order(order)

        customer.pay(order)
        restaurant.balance += order.total_price

        restaurant.serve_order(order)

        print("Order completed successfully")
        print("Customer money:", customer.money)
        print("Restaurant balance:", restaurant.balance)
        print("Order status:", order.status)

    except NotEnoughMoneyError as error:
        logging.exception(error)
        print(error)

    except EmptyOrderError as error:
        logging.exception(error)
        print(error)