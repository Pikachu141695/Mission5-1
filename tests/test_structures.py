import random
import unittest

from hash_map import HashMap
from linked_list import LinkedList
from min_heap import MinHeap


def contents(items: LinkedList) -> list:
    forward = list(items.iter_forward())
    assert forward == list(items.iter_backward())[::-1]
    assert len(forward) == len(items)
    return forward


class LinkedListTest(unittest.TestCase):
    def test_insert_delete_move(self) -> None:
        items = LinkedList()
        b = items.insert_front("b")
        items.insert_front("a")
        c = items.insert_back("c")
        items.move_to_front(c)
        self.assertEqual(contents(items), ["c", "a", "b"])
        self.assertEqual(items.remove(b), "b")
        self.assertEqual(items.delete_front(), "c")
        self.assertEqual(items.delete_back(), "a")
        self.assertEqual(contents(items), [])

    def test_errors(self) -> None:
        items = LinkedList()
        with self.assertRaises(IndexError):
            items.delete_front()
        with self.assertRaises(IndexError):
            items.delete_back()
        node = items.insert_back(1)
        with self.assertRaises(ValueError):
            LinkedList().remove(node)
        items.remove(node)
        with self.assertRaises(ValueError):
            items.move_to_front(node)

    def test_random(self) -> None:
        rng = random.Random(1)
        items, nodes = LinkedList(), []
        for step in range(3000):
            action = rng.randrange(5)
            if action == 0:
                nodes.insert(0, items.insert_front(step))
            elif action == 1:
                nodes.append(items.insert_back(step))
            elif nodes:
                node = nodes.pop(rng.randrange(len(nodes)))
                if action == 2:
                    items.remove(node)
                else:
                    items.move_to_front(node)
                    nodes.insert(0, node)
            self.assertEqual(contents(items), [n.value for n in nodes])


class HashMapTest(unittest.TestCase):
    def test_expands_after_seventh(self) -> None:
        store = HashMap()
        for i in range(6):
            store.put(f"k{i}", str(i))
        self.assertEqual((store.bucket_count, store.load_factor), (8, 0.75))
        store.put("k0", "new")
        self.assertEqual((store.bucket_count, len(store)), (8, 6))
        store.put("k6", "6")
        self.assertEqual(store.bucket_count, 16)
        self.assertEqual(store.get("k0"), "new")
        self.assertEqual([store.get(f"k{i}") for i in range(1, 7)], list("123456"))

    def test_collision_chain(self) -> None:
        store = HashMap()
        same = [f"x{i}" for i in range(500) if store.index_of(f"x{i}") == 0][:3]
        for key in same:
            store.put(key, key)
        self.assertTrue(store.delete(same[1]))
        self.assertFalse(store.delete(same[1]))
        self.assertEqual([store.get(k) for k in same], [same[0], None, same[2]])

    def test_random(self) -> None:
        rng = random.Random(2)
        store, expected = HashMap(), {}
        alphabet = ["", "a", "b", "키", " ", '"', "😀", "\udcff"]
        for step in range(8000):
            key = "".join(rng.choices(alphabet, k=rng.randrange(5)))
            action = rng.randrange(4)
            if action <= 1:
                store.put(key, str(step))
                expected[key] = str(step)
            elif action == 2:
                self.assertEqual(store.delete(key), expected.pop(key, None) is not None)
            else:
                self.assertEqual(store.get(key), expected.get(key))
                self.assertEqual(store.contains(key), key in expected)
            self.assertEqual(len(store), len(expected))
        self.assertEqual(sorted(store.keys()), sorted(expected))


class MinHeapTest(unittest.TestCase):
    def test_empty(self) -> None:
        with self.assertRaises(IndexError):
            MinHeap().peek()
        with self.assertRaises(IndexError):
            MinHeap().pop()

    def test_equal_priority_does_not_compare_values(self) -> None:
        heap = MinHeap()
        for _ in range(10):
            heap.push(1, object())
        self.assertEqual([heap.pop()[0] for _ in range(10)], [1] * 10)

    def test_random(self) -> None:
        rng = random.Random(3)
        heap, expected = MinHeap(), []
        for _ in range(5000):
            if expected and rng.random() < 0.45:
                self.assertEqual(heap.peek()[0], min(expected))
                priority = heap.pop()[0]
                self.assertEqual(priority, min(expected))
                expected.remove(priority)
            else:
                priority = rng.randrange(-50, 50)
                heap.push(priority, None)
                expected.append(priority)
            self.assertEqual(len(heap), len(expected))


if __name__ == "__main__":
    unittest.main()
