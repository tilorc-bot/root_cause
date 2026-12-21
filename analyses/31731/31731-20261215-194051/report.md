# Negative sizes in `multiset_combinations` (#31731)

All six failures have one cause. SymPy lets a negative requested size reach the loop that constructs combinations. Each group then produces a list of length zero. With no groups the generator ends silently, which also fails the check for `ValueError`.

## Where the empty lists come from

In `sympy/utilities/iterables.py` at `3de2294ddc`, `multiset_combinations` checks dictionary multiplicities and the upper bound on the requested size (lines 1320–1325).

```python
            if any(as_int(v) < 0 for v in m.values()):
                raise ValueError('counts cannot be negative')
            N = sum(m.values())
            if n > N:
                return
            g = [[k, m[k]] for k in ordered(m)]
```

For other inputs, lines 1327–1330 likewise check only the upper bound on `n`.

```python
            m = list(m)
            N = len(m)
            if n > N:
                return
```

Both paths produce groups `g` of elements and their counts. The following block handles them (lines 1341–1352).

```python
    if n > N or not n:
        yield []
    else:
        for i, (k, v) in enumerate(g):
            if v >= n:
                yield [k]*n
                v = n - 1
            for v in range(min(n, v), 0, -1):
                for j in multiset_combinations(None, n - v, g[i + 1:]):
                    rv = [k]*v + j
                    if len(rv) == n:
                        yield rv
```

For a negative integer `n`, the population `N` is at least zero and `n` is truthy. Both tests on line 1341 are false. Every group has `v >= 0 > n`, so line 1346 yields `[k]*n`. Python list repetition by a negative integer gives `[]`. When iteration resumes, `v = n - 1` makes the descending range start below its stop of zero. The range is empty, so execution never reaches recursion or the length check on line 1351. That check applies only to combinations assembled from recursive results.

## Experiments

I reran `repro.py` against the clean master tree and got six failures and nine passes. I then used `sys.settrace` on the function's code object while consuming each generator with `list()`. I recorded `N` and `g` at line 1341, the lines executed and the source line of each yield. Every yield in the table was `[]` from line 1346. None of these calls reached line 1342 or 1349.

| Failing check | N | Counts in g | Yields |
| --- | ---: | --- | ---: |
| `list n=-1` | 3 | 1, 1, 1 | 3 |
| `string n=-2` | 3 | 1, 1, 1 | 3 |
| `counts n=-2` | 5 | 3, 2 | 2 |
| `one distinct element n=-1` | 3 | 3 | 1 |
| `repeated unhashable elements n=-1` | 3 | 2, 1 | 2 |
| `empty input n=-1` | 0 | none | 0 |

The unhashable elements took the sorting and grouping fallback at lines 1334–1336 before reaching the same loop. For the empty input the last line executed was the loop header at 1344.

I held the population at five and the size at −2. Changing `{0: 5}` to `{0: 5, 1: 0}` changed the result from `[[]]` to `[[], []]`. Even the zero-count key contributed a yield, confirming that the number of stored groups determines the output count.

At size zero, both `[]` and `[1, 2, 3]` yielded exactly one empty combination from line 1342. At size two, `{0: 3, 1: 2}` produced `[[0, 0], [0, 1], [1, 1]]`, with the mixed pair coming from line 1352. The negative-count control raised at line 1321 and the oversized string request returned at line 1330.

I also reproduced the three reported outputs on SymPy 1.14.0. I traced the generator only on master and did not test noninteger sizes, caller-supplied internal `g` values or the full SymPy suite.

## Related issues

I found no other issue with evidence of this cause. I searched both tracker copies, including comments, for `multiset_combinations` and spelling variants such as “combinations of a multiset”. I also searched issue titles for multiset, combination, subset and `nC` terms, and issue text for calls to related functions with literal negative arguments. A search of master Python sources found only the recursive call to this function outside tests and docstrings.

- **#5584 and #6600** report duplicate, missing or malformed partitions in `multiset_partitions`. Both reports predate the introduction of `multiset_combinations` in commit `37c09930ee`, found with `git log -S'def multiset_combinations('`. I checked the 0.7.1 source cited in #6600. It has the partition function only. The mention of combinations in #6600 is a later review comment.
- **#12101** asks for a list of prime factors. A comment uses the sum of the multiplicities as the combination size, which is positive in both examples.
- **#21526** imports the generator but reports an integer conversion error in `nC(3, 2)`. Its traceback goes through `_multiset_histogram`. Profiling that call on 1.14.0 and master gave 3 without entering the generator.
- **#23342** asks about matrix permutations. The example code uses sizes `m` and `m - 1` for positive matrix widths and reports no failure in those calls.
- **#29117** is the closest negative-size report. I profiled `nP(3, -2)` on 1.14.0 and saw `nP` call `_nP` and return 1. Its integer branch computes an empty product. Master raised `ValueError`. Neither run called `multiset_combinations`.
- **#21863** concerns empty input with the default size in `multiset_permutations`. **#25065** concerns dictionary input to `multiset_partitions`. **#23056** discusses the performance of `subsets`. These involve separate generators and no negative-size call to this one.

#31733 and #31734 address #31731 directly and are pull requests. I did not search external links or attachments, reconstruct historical callers across all releases, or run the matrix enumeration code. The text search could miss reports using aliases without naming the function.
