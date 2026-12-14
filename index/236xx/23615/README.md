# 23615: [RFC] Replace S.Pi/2 with a constant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23615](https://github.com/sympy/sympy/issues/23615) |
| **State** | open |
| **Labels** | `Performance` |
| **Opened** | 2022-06-10 |
| **Updated** | 2022-06-23 |

## Body

In `trigoniometric.py` there are 62 expressions `S.Pi/2`. Most of then are not in critical paths, but they do take time to calculate.
```
%timeit S.Pi/2
3.42 µs ± 135 ns per loop (mean ± std. dev. of 7 runs, 100000 loops each)
``` 

About 800 ns is in the `sympify` of 2:
```
%timeit sympify(2)
793 ns ± 18.6 ns per loop (mean ± std. dev. of 7 runs, 1000000 loops each)
``` 
the rest in the division:
```
two=sympify(2)
%timeit S.Pi/two
2.5 µs ± 36.6 ns per loop (mean ± std. dev. of 7 runs, 100000 loops each)
```

Suggestion to improve this:

* replace all occurences of `S.Pi.2` with a constant `Pi_half`
* (optional) Register `Pi_half` to `sympy.core.singleton`



