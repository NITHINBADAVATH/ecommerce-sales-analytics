import unittest
from src.generate_data import generate
from src.pipeline import clean_orders

class TestPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clean, cls.rejected, cls.report=clean_orders(generate())
    def test_reconciliation(self):
        self.assertEqual(self.report,{'raw_rows':12060,'duplicate_rows':60,'invalid_rows':90,'clean_rows':11910,'rejected_rows':150})
    def test_validity(self):
        self.assertTrue(self.clean.order_id.is_unique)
        self.assertFalse(self.clean.isna().any().any())
        self.assertTrue((self.clean.quantity>0).all())
    def test_revenue(self):
        self.assertTrue((self.clean.loc[self.clean.status!='Delivered','revenue']==0).all())
        delivered=self.clean[self.clean.status=='Delivered']
        self.assertTrue((delivered.revenue==delivered.net_value).all())
    def test_missing_schema(self):
        with self.assertRaises(ValueError):
            clean_orders(generate().drop(columns='quantity'))

if __name__=='__main__': unittest.main()
