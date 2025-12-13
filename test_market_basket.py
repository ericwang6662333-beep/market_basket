import unittest
from market_basket_graph import MarketBasketGraph


class TestMarketBasketGraph(unittest.TestCase):

    def setUp(self):
        self.market = MarketBasketGraph()

    def test_basic_transaction(self):
        self.market.add_transaction(['Bread', 'Milk'])
        self.assertEqual(self.market.check_connection('Bread', 'Milk'), 1)
        self.assertEqual(self.market.check_connection('Milk', 'Bread'), 1)

    def test_frequency_counting(self):
        self.market.add_transaction(['Bread', 'Milk'])
        self.market.add_transaction(['Bread', 'Milk'])
        self.market.add_transaction(['Bread', 'Eggs'])
        self.assertEqual(self.market.check_connection('Bread', 'Milk'), 2)
        self.assertEqual(self.market.check_connection('Bread', 'Eggs'), 1)

    def test_get_recommendations(self):
        # Bread bought with Milk (2 times) and Eggs (1 time)
        self.market.add_transaction(['Bread', 'Milk'])
        self.market.add_transaction(['Bread', 'Milk'])
        self.market.add_transaction(['Bread', 'Eggs'])

        recs = self.market.get_recommendations('Bread')
        # Expect Milk first, then Eggs
        self.assertEqual(recs[0][0], 'Milk')
        self.assertEqual(recs[0][1], 2)
        self.assertEqual(recs[1][0], 'Eggs')

    def test_top_bundles(self):
        """Test finding the globally most popular pairs"""
        self.market.add_transaction(['A', 'B'])
        self.market.add_transaction(['A', 'B'])
        self.market.add_transaction(['A', 'B'])  # A-B weight 3
        self.market.add_transaction(['C', 'D'])  # C-D weight 1

        bundles = self.market.get_top_bundles(1)
        self.assertEqual(bundles[0][0], ('A', 'B'))
        self.assertEqual(bundles[0][1], 3)

    def test_edge_cases(self):
        """Test empty input and single items"""
        self.market.add_transaction([])
        self.assertEqual(len(self.market.graph), 0)

        # Single item (cannot form a pair)
        self.market.add_transaction(['Apple'])
        self.assertEqual(self.market.check_connection('Apple', 'Apple'), 0)

if __name__ == '__main__':
    unittest.main()