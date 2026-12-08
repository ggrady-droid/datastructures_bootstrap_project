
import unittest

class TestWorkoutTrackerBootstrap(unittest.TestCase):
    """Unit test suite validating our bootstrap custom HashTable and core domain logic."""

    def setUp(self):
        # Initialize a fresh table before each test
        self.table = HashTable(capacity=8, alpha=0.75)

    def test_basic_hash_table_operations(self):
        """Test basic insert, search, and delete operations without collisions."""
        self.assertTrue(self.table.insert("bench_press", "Chest"))
        self.assertEqual(self.table.search("bench_press"), "Chest")

        # Delete key and verify it's removed
        self.assertTrue(self.table.remove("bench_press"))
        self.assertIsNone(self.table.search("bench_press"))

    def test_hash_table_collision_resolution(self):
        """Verify that our linear probing handles collisions appropriately."""
        # We force keys that are likely to cause collisions depending on capacity
        self.assertTrue(self.table.insert("squat", "Legs"))
        self.assertTrue(self.table.insert("leg_press", "Legs"))

        # Ensure we can retrieve both successfully
        self.assertEqual(self.table.search("squat"), "Legs")
        self.assertEqual(self.table.search("leg_press"), "Legs")

    def test_hash_table_resizing(self):
        """Verify that HashTable resizes and rehashes when exceeding our load factor alpha (0.50)."""
        small_table = HashTable(capacity=4, alpha=0.5)

        # Inserting 2 elements in capacity 4 is 50% full (limit of alpha)
        small_table.insert("A", 1)
        small_table.insert("B", 2)

        original_capacity = small_table.capacity

        # This insertion should trigger a table_resize to double capacity
        small_table.insert("C", 3)

        self.assertGreater(small_table.capacity, original_capacity)
        self.assertEqual(small_table.search("A"), 1)
        self.assertEqual(small_table.search("B"), 2)
        self.assertEqual(small_table.search("C"), 3)

    def test_domain_weight_tracking_history(self):
        """Verify that updating user weight logs data points chronologically."""
        test_user = User("lift_heavy", "pass123", "Alex", 22, 180.0, "Male")
        self.assertEqual(len(test_user.weight_history), 1)
        self.assertEqual(test_user.weight_history[0]["weight"], 180.0)

        # Update weight and verify history grows
        test_user.update_weight(182.5)
        self.assertEqual(len(test_user.weight_history), 2)
        self.assertEqual(test_user.weight_history[1]["weight"], 182.5)

# Run the tests in the notebook cell
suite = unittest.TestLoader().loadTestsFromTestCase(TestWorkoutTrackerBootstrap)
unittest.TextTestRunner(verbosity=2).run(suite)
