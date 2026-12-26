from .entity import Buyer, Seller
from .item import Product, Bill  



class OrderType:
    # Do not change this enum
    ASC = 0
    DES = 1


class Statistics:
    def __init__(self, bills: list[Bill]):
        # Do not change this method
        self.bills = bills

    def find_top_sell_product(self) -> (Product, int):
        counts = {}
        for bill in self.bills:
            for product in bill.products:
                if product in counts:
                    counts[product] += 1
                else:
                    counts[product] = 1
        top_product = None
        top_count = 0
        for product in counts:
            if counts[product] > top_count:
                top_product = product
                top_count = counts[product]
        return (top_product, top_count)



    def find_top_two_sellers(self) -> list:
        totals = {}
        for bill in self.bills:
            if bill.seller in totals:
                totals[bill.seller] += bill.calculate_total()
            else:
                totals[bill.seller] = bill.calculate_total()
        sellers = sorted(totals, key=totals.get, reverse=True)
        return sellers[:2]

    def find_buyer_lowest_total_purchases(self) -> (Buyer, float):
        totals = {}
        for bill in self.bills:
            if bill.buyer in totals:
                totals[bill.buyer] += bill.calculate_total()
            else:
                totals[bill.buyer] = bill.calculate_total()
        lowest_buyer = min(totals, key=totals.get)
        return (lowest_buyer, totals[lowest_buyer])

    def order_products_by_tax(self, order_type: OrderType) -> tuple:
        totals = {}
        for bill in self.bills:
            for product in bill.products:
                if product in totals:
                    totals[product] += product.calculate_total_taxes()
                else:
                    totals[product] = product.calculate_total_taxes()
        descending = order_type == OrderType.DES
        return sorted(totals.items(), key=lambda x: x[1], reverse=descending)
    
    def show(self):
        # Do not change this method
        print("Bills")
        for bill in self.bills:
            bill.print()
