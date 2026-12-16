import unittest
from lru_cache import LRUCache
class TestLRUCache(unittest.TestCase):
    def test_get_missing_key_returns_minus_one(self):
        cache = LRUCache(2)
        self.assertEqual(cache.get(1),-1)
    def test_put_then_get(self):
        cache=LRUCache(2)
        cache.put(1,"A")
        self.assertEqual(cache.get(1),"A")
    def test_evicts_least_recently_used(self):
        cache= LRUCache(2)
        cache.put(1,"A")
        cache.put(2,"B")
        cache.put(3,"C")
        self.assertEqual(cache.get(1),-1)
        self.assertEqual(cache.get(2),"B")
        self.assertEqual(cache.get(3),"C")
    def test_get_makes_item_recent(self):
        cache=LRUCache(2)
        cache.put(1, "A")
        cache.put(2,"B")
        cache.get(1)
        cache.put(3,"C")
        self.assertEqual(cache.get(2),-1)
        self.assertEqual(cache.get(1),"A")
    def test_update_exisitin_key(self):
        cache=LRUCache(2)
        cache.put(1,"A")
        cache.put(1,"Z")
        self.assertEqual(cache.get(1),"Z")
        self.assertEqual(len(cache),1)
    def test_invalid_capacity_raises_error(self):
        with self.assertRaises(ValueError):
            LRUCache(0)
if __name__=="__main__":
    unittest.main()
