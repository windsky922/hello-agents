"""Run from code/chapter3 with python -m unittest -v bpe_test."""
import unittest

from BPE import encode, train


class BPETest(unittest.TestCase):
    def test_original_example(self):
        rules = train(["hug", "pug", "pun", "bun"], 4)
        self.assertEqual(rules, [
            ("u", "g"), ("ug", "</w>"), ("u", "n"), ("un", "</w>")
        ])
        self.assertEqual(encode("hug", rules), ["h", "ug"])

    def test_learned_pair_applies_to_unseen_word(self):
        rules = train(["智能体", "智能助手"], 1)
        self.assertEqual(encode("智能电台", rules), ["智能", "电", "台"])

    def test_frequency_of_repeated_words_is_preserved(self):
        self.assertEqual(train(["ab", "cd", "cd"], 1), [("c", "d")])

    def test_zero_and_exhausted_merges(self):
        self.assertEqual(encode("AI电台", train(["AI"], 0)), list("AI电台"))
        self.assertEqual(train(["猫"], 99), [("猫", "</w>")])
        self.assertEqual(train([], 4), [])

    def test_order_and_non_overlapping_merges(self):
        self.assertEqual(encode("aaa", [("a", "a")]), ["aa", "a"])
        self.assertEqual(encode("abc", [("a", "b"), ("ab", "c")]), ["abc"])

    def test_reject_reserved_input(self):
        for word in ["", "a b", "a\tb", "a</w>"]:
            with self.subTest(word=word), self.assertRaises(ValueError):
                encode(word, [])
        with self.assertRaises(ValueError):
            train(["abc"], -1)


if __name__ == "__main__":
    unittest.main()
