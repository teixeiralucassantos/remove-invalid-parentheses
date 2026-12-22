# remove-invalid-parentheses

Removing the minimum number of parentheses from a string to make
it valid, built entirely from scratch via breadth-first search
over the space of strings reachable by deleting one character at a
time.

## Decisions worth knowing

- **BFS, not DFS, is what guarantees a minimal answer**: exploring
  every string reachable with exactly `k` removals before any
  string reachable with `k + 1` means the first BFS level where any
  valid string appears is guaranteed to need the fewest removals
  possible - a depth-first search would find *a* valid string, but
  not necessarily one with the minimum number of removals.
- **Every valid string found at that same minimal level is
  collected and returned**, not just the first one encountered -
  there can be several equally-minimal ways to fix an expression
  (as the classic `"()())()"` example shows, with two different
  valid 6-character results), and the search deliberately finishes
  processing the entire current level before stopping, rather than
  returning as soon as it finds one.
- **Only `(` and `)` characters are ever candidates for removal** -
  every other character in the string is preserved exactly, which
  matters for a realistic use case like cleaning up a mangled code
  expression where the non-parenthesis content must stay intact.

## Usage

```python
from remove_invalid_parentheses import remove_invalid_parentheses

remove_invalid_parentheses("()())()")
# ['()()()', '(())()']
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: a mangled-code-
expression cleanup scenario, the classic textbook examples
(including one with non-parenthesis characters preserved),
degenerate cases, and 60 random strings matched against a brute-
force search that tries removal counts in increasing order.

- `test_many_random_strings_match_an_exhaustive_minimum_removal_search`
  is the strongest available correctness check - confirming both
  that the removal count BFS settles on is truly minimal and that
  every valid result at that count is found, not just one of them.

## Known limitations

- This is exponential in the worst case (as the problem itself is
  NP-hard-adjacent in general), since BFS can visit up to `2^n`
  distinct substrings for a string with no valid result at all;
  it is intended for reasonably short strings, not large documents.
- Results are deduplicated via the `visited` set but are not
  returned in any particular canonical order beyond
  insertion order at the minimal BFS level.
