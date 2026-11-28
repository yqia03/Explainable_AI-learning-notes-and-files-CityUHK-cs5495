import unittest
from attribution_lab import demo, drop, score

class PhraseDeletionTests(unittest.TestCase):
    def test_additive_words(self):
        words = ["clear", "calm"]
        self.assertEqual(drop(words, {0, 1}), drop(words, {0}) + drop(words, {1}))

    def test_phrase_is_not_additive(self):
        words = ["clear", "signs", "not", "crowded"]
        self.assertEqual(score(words), 4)
        self.assertEqual((drop(words, {2}), drop(words, {3}), drop(words, {2, 3})), (4, 2, 2))

    def test_adjacency_is_required(self):
        self.assertEqual(score(["not", "especially", "crowded"]), -2)

    def test_invalid_position(self):
        with self.assertRaises(IndexError):
            drop(["clear"], {1})

    def test_demo(self):
        self.assertIn("Paired deletion (not crowded): +2", demo())

if __name__ == "__main__":
    unittest.main()
