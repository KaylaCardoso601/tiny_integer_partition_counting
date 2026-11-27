import unittest

from tiny_integer_partition_counting import partition_count, partition_counts_up_to


class TestPartitionCount(unittest.TestCase):
    def test_small_known_values(self):
        # p(0)..p(10) from the standard sequence.
        self.assertEqual(
            partition_counts_up_to(10),
            [1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42],
        )

    def test_partition_count_matches_list(self):
        counts = partition_counts_up_to(20)
        for n in range(21):
            self.assertEqual(partition_count(n), counts[n])

    def test_known_larger_value(self):
        # p(100) = 190569292, a standard reference value.
        self.assertEqual(partition_count(100), 190569292)

    def test_zero(self):
        self.assertEqual(partition_count(0), 1)
        self.assertEqual(partition_counts_up_to(0), [1])

    def test_one(self):
        self.assertEqual(partition_count(1), 1)
        self.assertEqual(partition_counts_up_to(1), [1, 1])

    def test_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            partition_count(-1)
        with self.assertRaises(ValueError):
            partition_counts_up_to(-1)

    def test_non_integer_raises_type_error(self):
        with self.assertRaises(TypeError):
            partition_count(3.0)
        with self.assertRaises(TypeError):
            partition_counts_up_to("5")

    def test_bool_is_rejected(self):
        # bool is a subclass of int; we reject it explicitly to avoid
        # silently treating True as 1.
        with self.assertRaises(TypeError):
            partition_count(True)

    def test_list_length(self):
        self.assertEqual(len(partition_counts_up_to(50)), 51)

    def test_recurrence_consistency(self):
        # Verify the recurrence directly for a handful of n.
        counts = partition_counts_up_to(60)
        for n in range(1, 61):
            total = 0
            k = 1
            while True:
                g = k * (3 * k - 1) // 2
                if g > n:
                    break
                sign = 1 if k % 2 == 1 else -1
                total += sign * counts[n - g]
                g_neg = k * (3 * k + 1) // 2
                if g_neg > n:
                    break
                total += sign * counts[n - g_neg]
                k += 1
            self.assertEqual(counts[n], total, msg=f"n={n}")


if __name__ == "__main__":
    unittest.main()
