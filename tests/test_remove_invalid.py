import random
from itertools import combinations

from remove_invalid_parentheses import is_valid, remove_invalid_parentheses


def _brute_force(s):
    n = len(s)
    for removals in range(n + 1):
        results = set()
        for combo in combinations(range(n), removals):
            trimmed = "".join(ch for i, ch in enumerate(s) if i not in combo)
            if is_valid(trimmed):
                results.add(trimmed)
        if results:
            return sorted(results)
    return [""]


class TestIsValid:
    def test_balanced_parentheses(self):
        assert is_valid("(())") is True

    def test_unbalanced_extra_closing(self):
        assert is_valid("())") is False

    def test_unbalanced_extra_opening(self):
        assert is_valid("((") is False

    def test_non_parenthesis_characters_are_ignored(self):
        assert is_valid("(a+b)") is True


class TestRemoveInvalidParentheses:
    def test_a_classic_example_with_two_valid_results(self):
        result = sorted(remove_invalid_parentheses("()())()"))
        assert result == sorted(["()()()", "(())()"])

    def test_a_classic_example_with_a_non_parenthesis_character(self):
        result = sorted(remove_invalid_parentheses("(a)())()"))
        assert result == sorted(["(a)()()", "(a())()"])

    def test_a_string_with_no_valid_result_but_empty(self):
        assert remove_invalid_parentheses(")(") == [""]

    def test_an_already_valid_string_needs_no_removal(self):
        assert remove_invalid_parentheses("()") == ["()"]

    def test_an_empty_string(self):
        assert remove_invalid_parentheses("") == [""]


class TestRandomStressAgainstBruteForce:
    def test_many_random_strings_match_an_exhaustive_minimum_removal_search(self):
        """The core correctness property: BFS explores strings
        reachable with k removals entirely before any with k+1, so
        comparing against a brute-force search that tries removal
        counts in increasing order confirms both that the removal
        count found is truly minimal and that every valid result at
        that count is found, not just one of them."""
        rng = random.Random(1)
        for _ in range(60):
            s = "".join(rng.choice("()a") for _ in range(rng.randint(0, 8)))
            assert sorted(remove_invalid_parentheses(s)) == _brute_force(s)
