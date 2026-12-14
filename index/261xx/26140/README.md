# 26140: Canonicalisation of powers of negative numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26140](https://github.com/sympy/sympy/issues/26140) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2024-01-29 |
| **Updated** | 2024-09-18 |

## Body

I think that this evaluation rule should be changed:
```python
In [37]: a = cbrt(-1)

In [38]: b = cbrt(2)

In [39]: a
Out[39]: 
3 ____
╲╱ -1 

In [40]: b
Out[40]: 
3 ___
╲╱ 2 

In [41]: a*b
Out[41]: 
3 ____
╲╱ -2 

In [42]: cbrt(-2)
Out[42]: 
3 ____
╲╱ -2 
```
The rule used here is `(-1)**(1/n)*z**(1/n) -> (-z)**(1/n)`. I think that instead it would be better to apply this rule in reverse and always extract the minus sign like `(-z)**(1/n) -> (-1)**(1/n)*z**(1/n)` at least if `z` is an integer. For symbolic `z` the rule requires `z` to be nonnegative.

The reason I think that this is better is because it clearly separates the real surd from the complex one. With `I` (`= (-1)**(1/2)`) it already works like this:
```python
In [46]: sqrt(2)*I
Out[46]: √2⋅ⅈ

In [47]: sqrt(-2)
Out[47]: √2⋅ⅈ
```

I'm also unsure about this:
```python
In [64]: e = sqrt(-I) + I**(S(3)/2)

In [65]: e
Out[65]: 
  ____    3/2
╲╱ -ⅈ  + ⅈ   

In [66]: simplify(e)
Out[66]: 
  ____    3/2
╲╱ -ⅈ  + ⅈ   

In [67]: N(e)
Out[67]: 0.e-125 + 0.e-125⋅ⅈ
```
I think these two powers should simplify to the same form but probably neither is a good canonical form considering that we can also have powers of `-1`:
```python
In [68]: e2 = (-1)**(S(3)/4) - I**(S(3)/2)

In [69]: e2
Out[69]: 
   3/2       3/4
- ⅈ    + (-1)   

In [70]: simplify(e2)
Out[70]: 
   3/2       3/4
- ⅈ    + (-1)   

In [71]: e2.n()
Out[71]: 0.e-125 - 0.e-125⋅ⅈ
```
I think ideally we should be able to think of `I` as being `(-1)**(1/2)` and the canonicalisation of powers of `I` and `-1` should just treat it like that but just with the proviso that when we have a simple `sqrt(-1)` that can be turned into `I`.

So there could be two rules here:

- Extract negative numbers from powers like `cbrt(-2)` so that powers of `-1` are separate from powers of positive integers.
- Canonicalise all powers of `I` to be powers of `-1` unless they simplify to either `1` or `I`.

Then we have `sqrt(-I) -> sqrt(-1)*sqrt(I) -> I*sqrt(I) -> I**(3/2) -> (-1)**(3/4)` so that all of `sqrt(-I)`, `I**(3/2)` and `(-1)**(3/4)` canonicalise to the same form.

Another possibility would be to turn all powers of `-1` into powers of `I` which perhaps more clearly shows that they are not real: `(-1)**(p/q) -> I**(2*p/q)`.

In gh-25196 I think I have come to the conclusion that the best way to represent the roots of a polynomial like `x**n - a` is using powers of `-1` like:
```python
In [31]: p = x**5 + 1

In [32]: r = [(-1)**((2*S(n)+1)/5) for n in range(5)]

In [33]: r
Out[33]: 
⎡5 ____      3/5           2/5       4/5⎤
⎣╲╱ -1 , (-1)   , -1, -(-1)   , -(-1)   ⎦

In [34]: [p.subs(x, ri) for ri in r]
Out[34]: [0, 0, 0, 0, 0]
```
As powers of `I` it would be:
```python
In [72]: r2 = [I**(2*(2*S(n)+1)/5) for n in range(5)]

In [73]: r2
Out[73]: 
⎡ 2/5   6/5        4/5    8/5⎤
⎣ⅈ   , ⅈ   , -1, -ⅈ   , -ⅈ   ⎦

In [74]: [p.subs(x, ri) for ri in r2]
Out[74]: [0, 0, 0, 0, 0]
```

I think that this is better than the radical formulae currently given by roots and also better than complex exponentials:
```python
In [36]: [ri.rewrite(exp) for ri in r]
Out[36]: 
⎡ ⅈ⋅π   3⋅ⅈ⋅π        2⋅ⅈ⋅π    4⋅ⅈ⋅π⎤
⎢ ───   ─────        ─────    ─────⎥
⎢  5      5            5        5  ⎥
⎣ℯ   , ℯ     , -1, -ℯ     , -ℯ     ⎦

In [35]: roots(p)
Out[35]: 
⎧                                                       ________         ________                       ↪
⎪                                                      ╱ 5   √5         ╱ 5   √5                        ↪
⎪                      ________                √5⋅ⅈ⋅  ╱  ─ - ──    ⅈ⋅  ╱  ─ - ──              ________  ↪
⎨       1   √5        ╱ 5   √5        √5   1        ╲╱   8   8       ╲╱   8   8       1      ╱ 5   √5   ↪
⎪-1: 1, ─ + ── + ⅈ⋅  ╱  ─ - ── : 1, - ── + ─ - ───────────────── - ──────────────: 1, ─ +   ╱  ─ - ── ⋅ ↪
⎪       4   4      ╲╱   8   8         4    4           2                 2            4   ╲╱   8   8    ↪
⎩                                                                                                       ↪

↪                         ________         ________         ________            ________                ↪
↪                        ╱ √5   5         ╱ √5   5         ╱ 5   √5            ╱ 5   √5                 ↪
↪     ________   √5⋅ⅈ⋅  ╱  ── + ─    ⅈ⋅  ╱  ── + ─    ⅈ⋅  ╱  ─ - ──    √5⋅ⅈ⋅  ╱  ─ - ──            ____ ↪
↪    ╱ √5   5         ╲╱   8    8      ╲╱   8    8      ╲╱   8   8          ╲╱   8   8            ╱ 5   ↪
↪   ╱  ── + ─  - ───────────────── - ────────────── - ────────────── + ─────────────────: 1, -   ╱  ─ - ↪
↪ ╲╱   8    8            4                 4                4                  4               ╲╱   8   ↪
↪                                                                                                       ↪

↪                               ________         ________            ________            ________   ⎫
↪                              ╱ 5   √5         ╱ √5   5            ╱ 5   √5            ╱ √5   5    ⎪
↪ ____     ________       ⅈ⋅  ╱  ─ - ──    ⅈ⋅  ╱  ── + ─    √5⋅ⅈ⋅  ╱  ─ - ──    √5⋅ⅈ⋅  ╱  ── + ─    ⎪
↪  √5     ╱ √5   5    1     ╲╱   8   8       ╲╱   8    8         ╲╱   8   8          ╲╱   8    8    ⎬
↪  ── ⋅  ╱  ── + ─  + ─ - ────────────── + ────────────── + ───────────────── + ─────────────────: 1⎪
↪  8   ╲╱   8    8    4         4                4                  4                   4           ⎪
↪                                                                                                   ⎭
```
I'm finding though that expressions involving powers of `-1` and/or `I` simplify strangely.
