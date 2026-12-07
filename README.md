# medianlib

Tiny statistics helpers.

## Contract
`median(values)` returns the median of a non-empty sequence of numbers: the middle value for an odd
number of values, and the arithmetic mean of the two middle values for an even number of values.
It raises `ValueError` for an empty sequence.

Example: `median([1, 2, 3, 4])` is `2.5`.

> PatchProof product integration example (a deliberately defective toy package). Not a benchmark.
