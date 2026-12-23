import bisect
import random
import unittest

from bonus.binary_tree import from_level_order, height, inorder, levelorder, postorder, preorder
from bonus.bst import BinarySearchTree
from bonus.deque import Deque
from bonus.dynamic_array import DynamicArray


class DynamicArrayTest(unittest.TestCase):
    def test_grow_replace_pop(self) -> None:
        array = DynamicArray()
        for i in range(100):
            array.append(i)
        self.assertEqual((len(array), array.capacity), (100, 128))
        array.replace(50, "x")
        self.assertEqual((array.get(0), array.get(50), array.get(99)), (0, "x", 99))
        self.assertEqual([array.pop() for _ in range(3)], [99, 98, 97])
        self.assertEqual((len(array), array.capacity), (97, 128))

    def test_errors(self) -> None:
        array = DynamicArray()
        with self.assertRaises(IndexError):
            array.pop()
        array.append(1)
        for bad in [-1, 1, 4]:
            with self.assertRaises(IndexError):
                array.get(bad)
            with self.assertRaises(IndexError):
                array.replace(bad, 0)


class DequeTest(unittest.TestCase):
    def test_both_ends(self) -> None:
        line = Deque()
        line.push_back(2)
        line.push_front(1)
        line.push_back(3)
        self.assertEqual((line.peek_front(), line.peek_back(), len(line)), (1, 3, 3))
        self.assertEqual((line.pop_front(), line.pop_back(), line.pop_back()), (1, 3, 2))
        self.assertEqual(len(line), 0)
        for empty in [line.pop_front, line.pop_back, line.peek_front, line.peek_back]:
            with self.assertRaises(IndexError):
                empty()


class BinaryTreeTest(unittest.TestCase):
    def test_traversals(self) -> None:
        root = from_level_order([1, 2, 3, 4, 5, 6])
        self.assertEqual(preorder(root), [1, 2, 4, 5, 3, 6])
        self.assertEqual(inorder(root), [4, 2, 5, 1, 6, 3])
        self.assertEqual(postorder(root), [4, 5, 2, 6, 3, 1])
        self.assertEqual(levelorder(root), [1, 2, 3, 4, 5, 6])
        self.assertEqual(height(root), 3)
        self.assertIsNone(from_level_order([]))
        self.assertEqual(levelorder(None), [])


class BinarySearchTreeTest(unittest.TestCase):
    def test_random(self) -> None:
        rng = random.Random(4)
        tree = BinarySearchTree()
        expected: list = []  # 비교 기준: 정렬을 유지하는 list
        for _ in range(5000):
            value = rng.randrange(200)
            i = bisect.bisect_left(expected, value)
            present = i < len(expected) and expected[i] == value
            action = rng.randrange(3)
            if action == 0:
                self.assertEqual(tree.insert(value), not present)
                if not present:
                    expected.insert(i, value)
            elif action == 1:
                self.assertEqual(tree.delete(value), present)
                if present:
                    expected.pop(i)
            else:
                self.assertEqual(tree.search(value), present)
            self.assertEqual(len(tree), len(expected))
            self.assertEqual(tree.sorted_values(), expected)


if __name__ == "__main__":
    unittest.main()
