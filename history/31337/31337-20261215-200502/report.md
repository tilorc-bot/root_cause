# Fractional positions in Range indexing

All six failures have one cause. For a scalar index, `Range.__getitem__` accepts a finite position between zero (inclusive) and the range size (exclusive) without checking whether the position is integral. This can produce even an integer that lies between two consecutive elements. For example, position `3/2` in `Range(0, 10, 2)` gives 3, halfway between 2 and 4.

## Code path

In `sympy/sets/fancysets.py` at `3de2294ddc`, the scalar branch of `Range.__getitem__(self, i)` includes this test at lines 945–948.

```python
if not (all(i.is_integer or i.is_infinite
        for i in self.args) and ((self.stop - self.start)/
        self.step).is_extended_positive):
    raise ValueError('Invalid method for symbolic Range')
```

The generator binds its own `i` to each of `start`, `stop` and `step`. The caller's index never enters this test. All six indices bypass the special cases for 0 and −1 and reach lines 957–966.

```python
n = self.size  # must be known for any other index
rv = (self.stop if i < 0 else self.start) + i*self.step
if rv.is_infinite:
    raise ValueError(ooslice)
val = (rv - self.start)/self.step
rel = fuzzy_or([val.is_infinite,
                fuzzy_and([val.is_nonnegative,
                           (n - val).is_extended_positive])])
if rel:
    return rv
```

Here `rv` is the candidate element and `val` counts steps from the start. For the positive indices tested, subtracting the start and dividing by the step recovers the original fraction, even with a negative step. For the negative index on the even range, counting from the stop gives `val = 5 - 3/2 = 7/2`. All these positions satisfy both inequalities.

## Experiments

I ran the recorded checks on the clean master tree with `sys.settrace` restricted to `Range.__getitem__.__code__`. I inspected locals at line 965 and recorded the return line. Every row had `val.is_integer == False`, `val.is_infinite == False` and `rel == True`. All returned at line 966.

| Failing check | Range arguments | Index | n | val | Returned rv |
|---|---|---|---|---|---|
| float index | 10 | 1.5 | 10 | 1.5 | 1.5 |
| rational index | 10 | 3/2 | 10 | 3/2 | 3/2 |
| rational index on even range | 0, 10, 2 | 3/2 | 5 | 3/2 | 3 |
| negative rational index | 0, 10, 2 | −3/2 | 5 | 7/2 | 7 |
| descending range | 10, 0, −2 | 3/2 | 5 | 3/2 | 7 |
| right-infinite range | 3, oo, 2 | 3/2 | oo | 3/2 | 6 |

The four integer controls took the same return path with `val.is_integer == True`. The finite slice `Range(10)[1.5:3]` raised `TypeError` at `i.indices(self.size)` on line 843. The three independent membership checks excluded the reported results.

To isolate the effect of the bounds, I indexed `Range(0, 10, 2)` with exact rationals on either side of each limit. Indices `-9/2` and `9/2` returned 1 and 9. Indices `-11/2` and `11/2` gave positions `-1/2` and `11/2`, so `rel` became false and line 969 raised `IndexError`. I did not test arbitrary index objects, symbols of unknown integrality or the full SymPy suite.

## Related issues

I found no other issue with evidence of the same cause. I searched the local SymPy and mpmath issue bodies, titles and comments for `Range`, indexing and slicing, `__getitem__` tracebacks, descriptions of fractional or non-integer indices and references to #31337. I also checked subscripts on variables assigned a `Range`.

- **#31288 F2** concerns integer bounds in the same method. I compared commit `41cd04802e` with its parent `ed59bde027` and master. On the parent, `Range(10)[10]` returned 10 and `Range(0, oo)[1]` raised `IndexError`. On the other two trees these gave `IndexError` and 1 respectively. The commit changed the upper-bound predicate from `(n-val).is_nonnegative` to `(n - val).is_extended_positive`. All three trees still returned 3 for the even range at `Rational(3, 2)`. On the right-infinite range the old predicate rejected both integer and fractional positive positions because the difference was infinite. The new predicate accepts both, exposing the missing integrality check there too.
- **#31288 F1 and #17859** concern slice handling. On master `Range(0, oo)[:2]` produced the short `Range(0, 1, 1)` and `Range(-oo, oo)[::2]` raised `ValueError`. Both use integer slice components. **#31288 F3** concerns how the constructor computes a symbolic stop.
- **#17857 and #18999** show calls to `[-1]` on ranges with an infinite stop during printing and supremum evaluation. That special case precedes the arithmetic above. **#17858** concerns membership in a doubly infinite range.
- **#31275 V218–V219** concern symbolic endpoints in `as_relational` and `size`. **#6756** discusses non-integer steps for summation. **#31289 G7** concerns truncation of polynomial indices in `polytools.py`. None reports a fractional scalar lookup on a range.

I excluded pull requests such as #31340 from the issue list. I did not search external links, screenshots or discussions, or rerun the historical printing and membership reports. Text searches may miss indirect calls that never name `Range`.
