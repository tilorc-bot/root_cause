# 9769: Add even/odd facts for satask

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9769](https://github.com/sympy/sympy/issues/9769) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-08-01 |
| **Updated** | 2019-03-23 |

## Body

satask doesn't know how to deal with even/odd for Add. I think the relevant fact should be

``` py
(Add, Implies(AllArgs(Q.integer), Equivalent(OddNumberOfArgs(Q.odd), Q.odd)))
```

The `Implies(AllArgs(Q.integer), ...)` part makes it so that we know we only are dealing with integers, so that the facts "all integers are even or odd" and "even and odd are mutually exclusive" can work automatically. I believe `Equivalent(OddNumberOfArgs(Q.odd), Q.odd))` is enough, because it completely spells out the addition table modulo 2:

```
+ (mod 2) | 0  1
-----------------
       0  | 0  1
       1  | 1  0
```

it says "`x1 + x2 + ... = 1 (mod 2)` iff an odd number of `x1, x2, ...` are `1`".

The only thing that is missing here is the definition of `OddNumberOfArgs`. This fact is easy enough to implement naively:

```
class OddNumberOfArgs(UnevaluatedOnFree):
    def apply(self):
        return Xor(*[self.pred.rcall(arg) for arg in self.expr.args])
```

(recall that Xor is addition mod 2). The problem is that `to_cnf` for Xor grows exponentially:

```
In [3]: to_cnf(Xor(x, y))
Out[3]: (x ∨ y) ∧ (¬x ∨ ¬y)

In [4]: to_cnf(Xor(x, y, z))
Out[4]: (x ∨ y ∨ z) ∧ (x ∨ ¬y ∨ ¬z) ∧ (y ∨ ¬x ∨ ¬z) ∧ (z ∨ ¬x ∨ ¬y)

In [5]: to_cnf(Xor(x, y, z, t))
Out[5]:
(t ∨ x ∨ y ∨ z) ∧ (t ∨ x ∨ ¬y ∨ ¬z) ∧ (t ∨ y ∨ ¬x ∨ ¬z) ∧ (t ∨ z ∨ ¬x ∨ ¬y) ∧ (x ∨ y ∨ ¬t ∨ ¬z) ∧ (x ∨ z ∨ ¬t ∨ ¬y) ∧ (y ∨ z ∨ ¬t ∨ ¬x) ∧ (¬t ∨ ¬x ∨ ¬y ∨ ¬z
)
```

meaning that for additions of even a small size, this would be too big. What we need first is a more efficient to_cnf using Tseitin transformations (https://github.com/sympy/sympy/issues/7174).

Until then, we could implement this, but we'd need to limit the number of terms that we Xor (say, to four or five). 

Note that with this implementation, things like this work:

```
In [2]: satask(Q.even(x*(x + y)), Q.integer(x) & Q.odd(y))
Out[2]: True
```

which is pretty cool (the SAT solver deduces that if `x` is even then `x*(x + y)` is even because it has an even term, and if `x` is odd, then `x + y` even, so `x*(x + y)` is even, and it knows that integers are either even or odd).  

