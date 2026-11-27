"""Integer partition counting via the Euler pentagonal recurrence.

The recurrence is:

    p(n) = sum_{k != 0} (-1)^(k-1) p(n - g_k)

where the generalized pentagonal numbers are g_k = k(3k-1)/2 for integer k,
and p(n) = 0 for n < 0, p(0) = 1.

We compute p(0)..p(n) iteratively.  The inner loop walks the two signed
sequences of pentagonal numbers (k = 1, -1, 2, -2, ...) and stops as soon as
the next pentagonal number exceeds the current index.  This is O(n * sqrt(n))
time and O(n) memory, which is fine for the "moderate n" this library targets
(up to a few tens of thousands).
"""

from __future__ import annotations

__all__ = ["partition_count", "partition_counts_up_to"]


def partition_counts_up_to(n: int) -> list[int]:
    """Return ``[p(0), p(1), ..., p(n)]``.

    ``p(k)`` is the number of integer partitions of ``k``.  The first element
    is always ``1`` (the empty partition of zero).

    Raises ``TypeError`` if ``n`` is not an integer and ``ValueError`` if it is
    negative.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"n must be an int, got {type(n).__name__}")
    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}")

    # p[0] = 1; the rest are filled in below.
    p = [0] * (n + 1)
    p[0] = 1

    for m in range(1, n + 1):
        total = 0
        # k = 1, -1, 2, -2, ...  sign alternates as +, +, -, -, +, +, ...
        k = 1
        while True:
            g = k * (3 * k - 1) // 2
            if g > m:
                break
            sign = 1 if (k % 2 == 1) else -1
            total += sign * p[m - g]

            g_neg = k * (3 * k + 1) // 2
            if g_neg > m:
                break
            total += sign * p[m - g_neg]
            k += 1
        p[m] = total

    return p


def partition_count(n: int) -> int:
    """Return the number of integer partitions of ``n``.

    ``partition_count(0) == 1`` (the empty partition).  Raises ``TypeError``
    for non-integers and ``ValueError`` for negative input.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"n must be an int, got {type(n).__name__}")
    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}")
    return partition_counts_up_to(n)[n]
