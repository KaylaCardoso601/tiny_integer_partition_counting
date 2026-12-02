# tiny_integer_partition_counting

Computes the number of integer partitions of a non-negative integer `n` using
the Euler pentagonal recurrence.

```python
from tiny_integer_partition_counting import partition_count, partition_counts_up_to

partition_count(0)   # 1
partition_count(10)  # 42
partition_count(100) # 190569292

partition_counts_up_to(5)  # [1, 1, 2, 3, 5, 7]
```

## Why this exists

Partition counting shows up in combinatorics, in q-series identities, and as a
small benchmark for recurrence code.  The obvious dynamic program is the
O(n^2) coin-change style loop over part sizes; the pentagonal recurrence is
O(n * sqrt(n)) with the same O(n) memory, and it is short enough to read in
one sitting.  This library picks the pentagonal recurrence and nothing else:
it does not memoize across calls, it does not expose a streaming iterator, and
it does not try to be fast for n in the millions.  For the moderate n it
targets (say up to a few tens of thousands) it is more than enough, and the
whole implementation fits in one file.

## API

- `partition_count(n: int) -> int`
- `partition_counts_up_to(n: int) -> list[int]`

Both reject non-integer input with `TypeError` and negative input with
`ValueError`.  `bool` is rejected even though it is a subclass of `int`,
because `partition_count(True)` silently meaning `p(1)` is the kind of bug
that is easier to prevent than to debug.

## Edge case worth knowing

`partition_count(0)` is `1`, not `0`.  The empty partition counts as one
partition of zero, and the recurrence is built on that base case.  If you
want the number of *non-empty* partitions, subtract one yourself.

## Design notes

The window stores values eagerly rather than keeping running aggregates. Running
sums drift with floating point over long streams, and recomputing from a small
buffer is cheap enough that the drift is not worth the speed.

