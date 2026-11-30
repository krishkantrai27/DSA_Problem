class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_cnt = 0

        # Product -> Price Mapping
        self.price_map = {}

        for product, price in zip(products, prices):
            self.price_map[product] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_cnt += 1

        bill = 0

        for p, qty in zip(product, amount):
            bill += self.price_map[p] * qty

        if self.customer_cnt == self.n:
            self.customer_cnt = 0
            bill = bill * ((100 - self.discount) / 100)

        return bill