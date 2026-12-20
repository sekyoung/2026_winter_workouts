"""P01: Core types, mutability, comprehensions and unpacking.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p01_core_types
Unfinished functions show up as skipped tests.
"""
from collections import Counter, defaultdict

GIVEN = []


def append_bad(x, items=[]):  # noqa: B006  (the bug is the point)
    """Append x to items and return items.

    Keep the mutable default on purpose. The test shows why calling it twice surprises people.
    """
    raise NotImplementedError


def append_good(x, items=None):
    """Same as append_bad, without the shared-default bug: use None as the default."""
    raise NotImplementedError


def squares_of_evens(nums):
    """List of n*n for each even n in nums, using one list comprehension."""
    raise NotImplementedError


def invert(d):
    """Invert a dict {key: value} to {value: key} with a dict comprehension (values are unique)."""
    raise NotImplementedError


def group_by_first_letter(words):
    """{first letter: [words in original order]} using collections.defaultdict(list)."""
    raise NotImplementedError


def top_k_words(text, k):
    """The k most common lowercase words in text as [(word, count), ...]. Use collections.Counter."""
    raise NotImplementedError


def unique_in_order(seq):
    """Items of seq with duplicates removed, keeping first-seen order (use a set for 'seen')."""
    raise NotImplementedError


def head_and_tail(seq):
    """Return (first, rest) using star-unpacking: first, *rest = seq. rest is a list."""
    raise NotImplementedError


def deep_vs_shallow():
    """Show the copy trap. Build grid = [[0]*3 for _ in range(2)], then
    shallow = list(grid) and deep = copy.deepcopy(grid), then set grid[0][0] = 99.
    Return (shallow[0][0], deep[0][0]).  (Answer: (99, 0). Explain why in a comment.)
    """
    raise NotImplementedError
