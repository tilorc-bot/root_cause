# 19523: more specific Symbol.as_set

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19523](https://github.com/sympy/sympy/issues/19523) |
| **State** | open |
| **Labels** | `core`, `sets` |
| **Opened** | 2020-06-10 |
| **Updated** | 2020-06-11 |

## Body

Modified from #17341, the following is a more specific version of as_set for Symbol:

```python
    def as_set(self):
        from sympy.sets import FiniteSet, Intersection, Interval
        from sympy import oo, imageset
        sym = self
        sets = []
        if sym.is_integer:
            if sym.is_zero:
                return FiniteSet(0)
            elif sym.is_positive and sym.is_prime is False and \
                    sym.is_composite is False:
                return FiniteSet(1)
            sets.append(S.Integers)
        elif sym.is_rational:
            sets.append(S.Rationals)
        elif sym.is_real:
            sets.append(S.Reals)
        elif sym.is_complex:
            sets.append(S.Complexes)
        elif sym.is_commutative:
            return S.UniversalSet
        else:
            return S.EmptySet
        if sym.is_positive:
            sets.append(Interval.Lopen(0, oo))
        elif sym.is_nonnegative:
            sets.append(Interval(0, oo))
        elif sym.is_negative:
            sets.append(Interval.Ropen(-oo, 0))
        elif sym.is_nonpositive:
            sets.append(Interval(-oo, 0))
        if sym.is_even:
            i = Symbol('i')
            sets.append(imageset(i, 2*i, S.Integers))
        elif sym.is_odd:
            i = Symbol('i')
            sets.append(imageset(i, 2*i + 1, S.Integers))
        elif sym.is_prime:
            if sym.is_even:
                return FiniteSet(2)
            raise ValueError("can't represent primes with a set")
        return Intersection(*sets)
```

Currently, the result is `S.UniversalSet`.
