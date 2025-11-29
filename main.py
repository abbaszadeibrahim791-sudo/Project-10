import logging
import unittest
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s-%(levelname)s-%(message)s",
    filename="market.log",
    filemode="w"
)
class Market:
    def __init__(self):
        self.products = {
            "qelem":1,
            "defter":1,
            "corek":1,
            "su":5,
            "saqqiz":0.8,
        }
        logging.info("Marketimiz acildi")
    def buy(self,customer,product):
        if product not in self.products:
            logging.error(f"{product} bu mehsul qurtarib")
            return None
        price = self.products[product]
        logging.info(f"{customer.name} '{product}' alir.{price} manatdir")
        if customer.money<price:
            logging.error(f"{customer.name} pulun yoxdu.{customer.money} manat pulun var")
            return None
        customer.money-=price
        logging.info(f"{customer.name} '{product}' aldi.{customer.money} manat pulun qaldi")
        return price
class Customer:
    def __init__(self,name,money):
        self.name=name
        self.money=money
        logging.info(f"Yeni musteri {self.name}.{self.money} manat pulun var")
class TestMarket(unittest.TestCase):
    def test_market_buy(self):
        market=Market()
        adam=Customer("Ibrahim",10)
        r1=market.buy(adam,"saqqiz")
        self.assertEqual(r1,0.8)
        adam2=Customer("Orxan",1)
        r2=market.buy(adam2,"su")
        self.assertIsNone(r2)
        r3=market.buy(adam,"telefon")
        self.assertIsNone(r3)
if __name__=="__main__":
    unittest.main()