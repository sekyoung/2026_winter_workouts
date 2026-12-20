from wbtools import todo


def test_mutable_default(ex):
    a = todo(ex.append_bad, 1)
    b = ex.append_bad(2)
    assert b == [1, 2] and a is b  # same list object both times!
    assert todo(ex.append_good, 1) == [1]
    assert ex.append_good(2) == [2]


def test_comprehensions(ex):
    assert todo(ex.squares_of_evens, range(7)) == [0, 4, 16, 36]
    assert todo(ex.invert, {"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_grouping(ex):
    g = todo(ex.group_by_first_letter, ["apple", "bob", "avocado", "banana", "cat"])
    assert g == {"a": ["apple", "avocado"], "b": ["bob", "banana"], "c": ["cat"]}


def test_counter(ex):
    assert todo(ex.top_k_words, "the cat and The dog and the bird", 2) == [("the", 3), ("and", 2)]


def test_unique(ex):
    assert todo(ex.unique_in_order, [3, 1, 3, 2, 1]) == [3, 1, 2]


def test_unpack(ex):
    assert todo(ex.head_and_tail, (1, 2, 3)) == (1, [2, 3])


def test_copy(ex):
    assert todo(ex.deep_vs_shallow) == (99, 0)
