"""P01: Core types, mutability, comprehensions and unpacking (reference solutions).

The everyday Python you need before anything else: what is copied and what is shared,
how dicts and sets save you loops, and how comprehensions replace most for-loops.
"""
from collections import Counter, defaultdict

GIVEN = []


def append_bad(x, items=[]):  # noqa: B006  (the bug is the point)
    """Append x to items and return items.

    Keep the mutable default on purpose. The test shows why calling it twice surprises people.
    """
    items.append(x)
    return items


def append_good(x, items=None):
    """Same as append_bad, without the shared-default bug: use None as the default."""
    if items is None:
        items = []
    items.append(x)
    return items


def squares_of_evens(nums):
    """List of n*n for each even n in nums, using one list comprehension."""
    return [n * n for n in nums if n % 2 == 0]


def invert(d):
    """Invert a dict {key: value} to {value: key} with a dict comprehension (values are unique)."""
    return {v: k for k, v in d.items()}


def group_by_first_letter(words):
    """{first letter: [words in original order]} using collections.defaultdict(list)."""
    groups = defaultdict(list)
    for w in words:
        groups[w[0]].append(w)
    return dict(groups)


def top_k_words(text, k):
    """The k most common lowercase words in text as [(word, count), ...]. Use collections.Counter."""
    return Counter(text.lower().split()).most_common(k)


def unique_in_order(seq):
    """Items of seq with duplicates removed, keeping first-seen order (use a set for 'seen')."""
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def head_and_tail(seq):
    """Return (first, rest) using star-unpacking: first, *rest = seq. rest is a list."""
    first, *rest = seq
    return first, rest


def deep_vs_shallow():
    """Show the copy trap. Build grid = [[0]*3 for _ in range(2)], then
    shallow = list(grid) and deep = copy.deepcopy(grid), then set grid[0][0] = 99.
    Return (shallow[0][0], deep[0][0]).  (Answer: (99, 0). Explain why in a comment.)
    """
    import copy

    grid = [[0] * 3 for _ in range(2)]
    shallow = list(grid)          # new outer list, same inner lists
    deep = copy.deepcopy(grid)    # new everything
    grid[0][0] = 99
    return shallow[0][0], deep[0][0]
