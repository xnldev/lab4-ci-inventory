import unittest
from inventory import OrganizationInventory, Resource

class TestOrganizationInventory(unittest.TestCase):
    def setUp(self):
        """set up a fresh inv instance"""
        self.inv = OrganizationInventory(organization_name="TechCorp")
        self.inv.add_resource("RES-01", "Laptop Dell XPS", "IT Equipment", 10, 1200.0)
        self.inv.add_resource("RES-02", "Office Chair", "Furniture", 25, 150.0)

    # pos test 
    # initial stock and total value
    def test_calculate_total_value(self):
        # 10 * 1200 + 25 * 150 = 12000 + 3750 = 15750
        self.assertEqual(self.inv.calculate_total_value(), 15750.0)

    # pos test
    # updating quantity
    def test_update_quantity_positive(self):
        new_qty = self.inv.update_quantity("RES-01", 5)
        self.assertEqual(new_qty, 15)
        self.assertEqual(self.inv.resources["RES-01"].quantity, 15)

    # pos test
    # filtering by category
    def test_get_by_category(self):
        it_items = self.inv.get_by_category("it equipment")
        self.assertEqual(len(it_items), 1)
        self.assertEqual(it_items[0].name, "Laptop Dell XPS")

    # pos test
    # decommission resource
    def test_decommission_resource(self):
        removed = self.inv.decommission_resource("RES-02")
        self.assertEqual(removed.resource_id, "RES-02")
        self.assertNotIn("RES-02", self.inv.resources)

    # neg test
    # invalid resource params raise ValueError
    def test_invalid_resource_values(self):
        with self.assertRaises(ValueError):
            Resource("RES-BAD", "Broken", "IT", quantity=-5, unit_price=100.0)
        
        with self.assertRaises(ValueError):
            Resource("RES-BAD", "Broken", "IT", quantity=5, unit_price=-10.0)

    # negative test
    # duplicate ID raises ValueError
    def test_duplicate_id_raises_error(self):
        with self.assertRaises(ValueError):
            self.inv.add_resource("RES-01", "Another Laptop", "IT", 2, 900.0)

    # negative test
    # insufficient stock raises ValueError
    def test_insufficient_stock_raises_error(self):
        with self.assertRaises(ValueError):
            self.inv.update_quantity("RES-01", -20)

    # negative test
    # unknown resource raises KeyError
    def test_unknown_resource_raises_key_error(self):
        with self.assertRaises(KeyError):
            self.inv.update_quantity("UNKNOWN-ID", 1)
        
        with self.assertRaises(KeyError):
            self.inv.decommission_resource("UNKNOWN-ID")

if __name__ == "__main__":
    unittest.main()