from .entity import Buyer, Seller
from .item import Bill, Product

class OrderType:
    # Do not change this enum
    ASC = 0
    DES = 1


class Statistics:
    def __init__(self, bills: list[Bill]):
        # Do not change this method
        self.bills = bills

    def find_top_sell_product(self) -> (Product, int):
      appearances = {}
      for bill in self.bills:
        for product in bill.products:

                if product in appearances:
                    appearances[product] += product.quantity
                else:
                    appearances[product] = product.quantity

        if not appearances:
            return None, 0
        top_product = max(appearances, key=appearances.get)
        return top_product, appearances[top_product]

    def find_top_two_sellers(self) -> list:
        seller_sales = {}

        for bill in self.bills:

            seller = bill.seller
            total = bill.calculate_total()

            if seller in seller_sales:
                seller_sales[seller] += total
            else:
                seller_sales[seller] = total

        ordered_sellers = sorted(seller_sales.items(), key=lambda item: item[1], reverse=True)
        return [seller for seller, total in ordered_sellers[:2]]
        
    def find_buyer_lowest_total_purchases(self) -> (Buyer, float):
        buyer_purchases = {}

        for bill in self.bills:

            buyer = bill.buyer
            total = bill.calculate_total()

            if buyer in buyer_purchases:
                buyer_purchases[buyer] += total
            else:
                buyer_purchases[buyer] = total

        if not buyer_purchases:
            return None, 0.0

        lowest_buyer = min(buyer_purchases,key=buyer_purchases.get)
        return lowest_buyer, buyer_purchases[lowest_buyer]

    def order_products_by_tax(self, order_type: OrderType) -> tuple:
        product_taxes = {}

        for bill in self.bills:
            for product in bill.products:

                if product in product_taxes:
                    product_taxes[product] += product.calculate_total_taxes()
                else: 
                    product_taxes[product] = product.calculate_total_taxes()
                
        reverse = (order_type == OrderType.DES)
        ordered_products = sorted(product_taxes.items(),key=lambda item: item[1],reverse=reverse)
        return ordered_products

    def show(self):
        # Do not change this method
        print("Bills")
        for bill in self.bills:
            bill.print()
