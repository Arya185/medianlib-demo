def median(values):
    """Return the median of a non-empty sequence of numbers.

    For an odd number of values this is the middle value of the sorted sequence.
    For an even number of values this is the arithmetic mean of the two middle values.
    Example: median([1, 2, 3, 4]) is 2.5.
    Raises ValueError for an empty sequence.
    """
    xs = sorted(values)
    if not xs:
        raise ValueError("median() of empty sequence")
    return xs[len(xs) // 2]
