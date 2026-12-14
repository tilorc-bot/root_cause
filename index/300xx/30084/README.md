# 30084: Improvements for trigonometric integration

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30084](https://github.com/sympy/sympy/issues/30084) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-17 |
| **Updated** | 2026-07-22 |

## Body

At the moment, to integrate functions of type ${R}(\sin(x), \cos(x))$, the following rewriting is performed by `heurisch`:

https://github.com/sympy/sympy/blob/b11031ed289b1f02325d219e819d50a6b73166a8/sympy/integrals/heurisch.py#L396-L399

However, rewriting sine and cosine in terms of the tangent introduces discontinuities that the paper *The Evaluation of Trigonometric Integrals Avoiding Spurious Discontinuities*, by D. J. Jeffrey and A. D. Rich, calls spurious.

In the case of a rewriting in terms of `tan(x/2)`, the paper proposes adding the following correction term to the antiderivative:

```math
K\left\lfloor\frac{x-\pi}{2\pi}\right\rfloor
```

where $\widehat{F}(x)$ denotes the local antiderivative containing the spurious discontinuities, and

```math
K
=
\lim_{x\to\pi^-}\widehat{F}(x)
-
\lim_{x\to\pi^+}\widehat{F}(x)
```

At the moment, this correction is performed in a rather heuristic way inside `Integral.doit()`:

https://github.com/sympy/sympy/blob/b11031ed289b1f02325d219e819d50a6b73166a8/sympy/integrals/integrals.py#L647-L649

Indeed, if, after integrating in this way, a term of the form $\arctan(c\tan(x/2))$ appears, assuming that the coefficient $c$ is real and nonzero, its contribution to the jump depends only on the sign of $c$ and is exactly $\pi\,\mathrm{sgn}(c)$. In fact,

```math
\lim_{x\to\pi^-}
\arctan\left(c\tan\left(\frac{x}{2}\right)\right)
=
\frac{\pi}{2}\,\mathrm{sgn}(c)
```

while

```math
\lim_{x\to\pi^+}
\arctan\left(c\tan\left(\frac{x}{2}\right)\right)
=
-\frac{\pi}{2}\,\mathrm{sgn}(c)
```

Therefore,

```math
K
=
\frac{\pi}{2}\,\mathrm{sgn}(c)
-
\left(-\frac{\pi}{2}\,\mathrm{sgn}(c)\right)
=
\pi\,\mathrm{sgn}(c)
```

This approach currently has several issues. First of all, there are conceptual errors in the correction.

Indeed this approach only makes sense when the integration variable is real. Otherwise, the correction loses its meaning, since it should depend on the path being followed.

Second, `sign(coeff)` is used without knowing whether `coeff` is a real or a complex number.

Finally, this correction is applied only to arctangent terms, whereas an actual limit should be computed.

For example, consider:

```python
In [18]: f = 1/(sqrt(2) + cos(x))

In [20]: integrate(f, (x, 0, 2*pi))
Out[20]: 0

```

This result is incorrect. This happens because

```python
In [19]: integrate(f, x)
Out[19]: 
        ⎛   ⎛x⎞       __________⎞          ⎛   ⎛x⎞       __________⎞ 
   ⅈ⋅log⎜tan⎜─⎟ - ⅈ⋅╲╱ 2⋅√2 + 3 ⎟     ⅈ⋅log⎜tan⎜─⎟ + ⅈ⋅╲╱ 2⋅√2 + 3 ⎟ 
        ⎝   ⎝2⎠                 ⎠          ⎝   ⎝2⎠                 ⎠ 
- ──────────────────────────────── + ────────────────────────────────
      __________        __________       __________        __________
  - ╲╱ 2⋅√2 + 3  + √2⋅╲╱ 2⋅√2 + 3    - ╲╱ 2⋅√2 + 3  + √2⋅╲╱ 2⋅√2 + 3 
```

does not contain any arctangent term, even though the rewriting in terms of `tan(x/2)` was performed.

Applying the approach described in the paper (the Weierstrass substitution followed by a correction computed through the limit) would instead give the correct result (I have tested this).

The second problem is that this correction is performed inside `Integral.doit()`. This is a kind of patch which, however, is not correct. In fact, the correction should be applied only when we are the ones introducing the discontinuity, and it should be implemented in the code where that discontinuity is introduced.

This can cause various problems, such as the one reported in issue #20898, where a correction involving `floor` is applied even though it is not necessary (atan is elevated to the second power, so the heuristic limit is not correct).

What I think is that this rewriting could be completely removed from `heurisch`, and a Weierstrass substitution could instead be applied inside `manualintegrate`, performing there the correction highlighted by the paper.

First of all, this would have the advantage of applying the patch not inside `Integral.doit()`, but in the place where the discontinuity is introduced.

Moreover, it would greatly speed up the integration of trigonometric integrals, which can take a very long time after the rewriting.

Finally, it would make it possible to solve integrals that are currently not evaluated even by the generic `integrate`, such as

```python
f = 1/(2 + cos(x)**2)
f = 1/(sin(x) + cos(x)**2)
```

and many others.

Indeed, the Weierstrass substitution simply transforms the integral into a rational one, which can then be handled by `ratint` or by the current rational integration implementation in `manualintegrate`.

The only real disadvantage could be, in some cases, the handling of `Piecewise` expressions with generic symbols. For example, at the moment:

<details>
<summary>Current output</summary>

```python
In [14]: f = 1/(1 + a*cos(x))

In [15]: integrate(f, x)
Out[15]:
⎧                                             ⎛x⎞
⎪                                          tan⎜─⎟
⎪                                             ⎝2⎠
⎪
⎪                                           -1
⎪                                          ──────
⎪                                             ⎛x⎞
⎪                                          tan⎜─⎟
⎪                                             ⎝2⎠
⎨
⎪         ⎛      _______________         ⎞               ⎛    _______________         ⎞
⎪         ⎜     ╱   a       1         ⎛x⎞⎟               ⎜   ╱   a       1         ⎛x⎞⎟
⎪      log⎜-   ╱  ───── + ─────  + tan⎜─⎟⎟            log⎜  ╱  ───── + ─────  + tan⎜─⎟⎟
⎪         ⎝  ╲╱   a - 1   a - 1       ⎝2⎠⎠               ⎝╲╱   a - 1   a - 1       ⎝2⎠⎠
⎪- ─────────────────────────────────────────── + ───────────────────────────────────────────
⎪        _______________       _______________         _______________       _______________
⎪       ╱   a       1         ╱   a       1           ╱   a       1         ╱   a       1
⎪  a⋅  ╱  ───── + ─────  -   ╱  ───── + ─────    a⋅  ╱  ───── + ─────  -   ╱  ───── + ─────
⎩    ╲╱   a - 1   a - 1    ╲╱   a - 1   a - 1      ╲╱   a - 1   a - 1    ╲╱   a - 1   a - 1

    for a = 1

    for a = -1

    otherwise
```

</details>

</details>


Whereas, by applying the Weierstrass substitution and using the generic `ratint`, we would obtain:

<details>
<summary>Weierstrass + ratint output</summary>

```python
In [6]: f = 1/( 1 + a*cos(x))

In [7]:  f_sub = f.subs(cos(x), (1 -u**2)/(1 + u**2))*2/(1 + u**2)

In [8]: integrate(f_sub, u)
Out[8]: 
      _________________    ⎛        _________________           _________________⎞       ___ ↪
     ╱        1            ⎜       ╱        1                  ╱        1        ⎟      ╱    ↪
-   ╱  ─────────────── ⋅log⎜- a⋅  ╱  ───────────────  + u -   ╱  ─────────────── ⎟ +   ╱  ── ↪
  ╲╱   (a - 1)⋅(a + 1)     ⎝    ╲╱   (a - 1)⋅(a + 1)        ╲╱   (a - 1)⋅(a + 1) ⎠   ╲╱   (a ↪

↪ ______________    ⎛      _________________           _________________⎞
↪      1            ⎜     ╱        1                  ╱        1        ⎟
↪ ───────────── ⋅log⎜a⋅  ╱  ───────────────  + u +   ╱  ─────────────── ⎟
↪  - 1)⋅(a + 1)     ⎝  ╲╱   (a - 1)⋅(a + 1)        ╲╱   (a - 1)⋅(a + 1) ⎠

```

</details>

However, this is a problem with `ratint`, which does not handle Piecewise expressions at all, as I explained in [this comment](https://github.com/sympy/sympy/pull/29654#discussion_r3595253385).

Moreover, it should be taken into account that, when performing the substitution inside `manualintegrate`, `ratint` should be used only as a fallback, that is, when there are non-factorable denominators of degree three or higher (right now it is not used, but several rationalising substitutions are being added so I think it is becoming more and more necessary).

Indeed, on the branch of PR #30037, where I improve rational integration inside `manualintegrate`, the result is:

<details>
<summary>Weierstrass + manualintegrate</summary>

```python
In [18]: f = 1/(1 + a*cos(x))

In [19]: f_sub = f.subs(
   ...:     cos(x),
   ...:     (1 - u**2)/(1 + u**2)
   ...: )*2/(1 + u**2)

In [20]: integrate(f_sub, u, manual=True)
Out[20]:
   ⎛⎧        -u                      ⎞
   ⎜⎪        ───           for a = 1 ⎟
   ⎜⎪         2                      ⎟
   ⎜⎪                                ⎟
   ⎜⎪         1                      ⎟
   ⎜⎪        ───           for a = -1⎟
   ⎜⎪        2⋅u                     ⎟
   ⎜⎪                                ⎟
   ⎜⎪     ⎛     u      ⎞             ⎟
-2⋅⎜⎨ atan⎜────────────⎟             ⎟
   ⎜⎪     ⎜    ________⎟             ⎟
   ⎜⎪     ⎜   ╱ -a - 1 ⎟             ⎟
   ⎜⎪     ⎜  ╱  ────── ⎟             ⎟
   ⎜⎪     ⎝╲╱   a - 1  ⎠             ⎟
   ⎜⎪────────────────────  otherwise ⎟
   ⎜⎪    ________                    ⎟
   ⎜⎪   ╱ -a - 1                     ⎟
   ⎜⎪  ╱  ────── ⋅(a - 1)            ⎟
   ⎝⎩╲╱   a - 1                      ⎠
```

</details>

This result is correct after substituting back.

I also hope to fix the handling of `Piecewise` expressions in `ratint` in the future, but this would be a rather large undertaking.

In any case, with exact numbers, the result would always be correct, which is not currently the case in the integration module. I also have doubts about the complete correctness of the `Piecewise` expressions produced elsewhere in the integration module.

Another limitation from the paper is that applying the correction term in the symbolic case does not always produce a short result. For example, in this case (` f = 1/(1 + a*cos(x))`):

<details>
<summary>Symbolic limits</summary>

```python
In [31]: F_int = integrate(f_sub, u)

In [32]: F_int
Out[32]:
      _________________    ⎛        _________________           _________________⎞       ___ ↪
     ╱       -1            ⎜       ╱       -1                  ╱       -1        ⎟      ╱    ↪
-   ╱  ─────────────── ⋅log⎜- a⋅  ╱  ───────────────  + u -   ╱  ─────────────── ⎟ +   ╱  ── ↪
  ╲╱   (a - 1)⋅(a + 1)     ⎝    ╲╱   (a - 1)⋅(a + 1)        ╲╱   (a - 1)⋅(a + 1) ⎠   ╲╱   (a ↪

↪ ______________    ⎛      _________________           _________________⎞
↪     -1            ⎜     ╱       -1                  ╱       -1        ⎟
↪ ───────────── ⋅log⎜a⋅  ╱  ───────────────  + u +   ╱  ─────────────── ⎟
↪  - 1)⋅(a + 1)     ⎝  ╲╱   (a - 1)⋅(a + 1)        ╲╱   (a - 1)⋅(a + 1) ⎠

In [33]: limit(F_int, u, -oo)
Out[33]:
                       ⎛                           ⎛     ⎛                                   ↪
                       ⎜                           ⎜     ⎜                       2⋅re(a)⋅im( ↪
                       ⎜                           ⎜atan2⎜────────────────────────────────── ↪
                       ⎜                           ⎜     ⎜  4          2      2          2   ↪
                       ⎜                           ⎜     ⎝re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a ↪
             ________  ⎜    ⎛       ________⎞   sin⎜──────────────────────────────────────── ↪
            ╱  -1      ⎜    ⎜      ╱  -1    ⎟      ⎝                                         ↪
- 2⋅ⅈ⋅π⋅   ╱  ────── ⋅θ⎜- im⎜a⋅   ╱  ────── ⎟ - ──────────────────────────────────────────── ↪
          ╱    2       ⎜    ⎜    ╱    2     ⎟                                                ↪
        ╲╱    a  - 1   ⎜    ⎝  ╲╱    a  - 1 ⎠                                                ↪
                       ⎝                                                                     ↪

↪                                                          2                                 ↪
↪ a)                                                     re (a)                              ↪
↪ ─────────────────────────, - ─────────────────────────────────────────────────────────── + ↪
↪       4          2             4          2      2          2        4          2          ↪
↪ ) + im (a) + 2⋅im (a) + 1    re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a) + im (a) + 2⋅im (a) + 1   ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                                                                                       2    ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                                                         __________________________________ ↪
↪                                                      4 ╱   4          2      2          2  ↪
↪                                                      ╲╱  re (a) + 2⋅re (a)⋅im (a) - 2⋅re ( ↪

↪                              2                                                             ↪
↪                            im (a)                                                          ↪
↪  ─────────────────────────────────────────────────────────── + ─────────────────────────── ↪
↪    4          2      2          2        4          2            4          2      2       ↪
↪  re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a) + im (a) + 2⋅im (a) + 1   re (a) + 2⋅re (a)⋅im (a) -  ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                                                                                            ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪ ___________________________                                                                ↪
↪        4          2                                                                        ↪
↪ a) + im (a) + 2⋅im (a) + 1                                                                 ↪

↪                                 ⎞⎞   ⎞                        ⎛                         ⎛  ↪
↪   1                             ⎟⎟   ⎟                        ⎜                         ⎜  ↪
↪ ────────────────────────────────⎟⎟   ⎟                        ⎜                         ⎜a ↪
↪     2        4          2       ⎟⎟   ⎟                        ⎜                         ⎜  ↪
↪ 2⋅re (a) + im (a) + 2⋅im (a) + 1⎠⎟   ⎟                        ⎜                         ⎜  ↪
↪ ─────────────────────────────────⎟   ⎟              ________  ⎜  ⎛       ________⎞   sin⎜─ ↪
↪                                  ⎠   ⎟             ╱  -1      ⎜  ⎜      ╱  -1    ⎟      ⎝  ↪
↪ ──────────────────────────────────, 0⎟ + 2⋅ⅈ⋅π⋅   ╱  ────── ⋅θ⎜im⎜a⋅   ╱  ────── ⎟ + ───── ↪
↪                                      ⎟           ╱    2       ⎜  ⎜    ╱    2     ⎟         ↪
↪                                      ⎟         ╲╱    a  - 1   ⎜  ⎝  ╲╱    a  - 1 ⎠         ↪
↪                                      ⎠                        ⎝                            ↪

↪     ⎛                                                                                      ↪
↪     ⎜                       2⋅re(a)⋅im(a)                                                  ↪
↪ tan2⎜───────────────────────────────────────────────────────────, - ────────────────────── ↪
↪     ⎜  4          2      2          2        4          2             4          2      2  ↪
↪     ⎝re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a) + im (a) + 2⋅im (a) + 1    re (a) + 2⋅re (a)⋅im ( ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                                                                                            ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                                                                                            ↪
↪                                                                                            ↪
↪                                                                                            ↪

↪       2                                                             2                      ↪
↪     re (a)                                                        im (a)                   ↪
↪ ───────────────────────────────────── + ────────────────────────────────────────────────── ↪
↪          2        4          2            4          2      2          2        4          ↪
↪ a) - 2⋅re (a) + im (a) + 2⋅im (a) + 1   re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a) + im (a) + 2⋅i ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                                    2                                                       ↪
↪ ────────────────────────────────────────────────────────────────────────────────────────── ↪
↪      _____________________________________________________________                         ↪
↪   4 ╱   4          2      2          2        4          2                                 ↪
↪   ╲╱  re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a) + im (a) + 2⋅im (a) + 1                          ↪

↪                                                                        ⎞⎞   ⎞
↪                                          1                             ⎟⎟   ⎟
↪ ───────── + ───────────────────────────────────────────────────────────⎟⎟   ⎟
↪  2            4          2      2          2        4          2       ⎟⎟   ⎟
↪ m (a) + 1   re (a) + 2⋅re (a)⋅im (a) - 2⋅re (a) + im (a) + 2⋅im (a) + 1⎠⎟   ⎟
↪ ────────────────────────────────────────────────────────────────────────⎟   ⎟
↪                                                                         ⎠   ⎟
↪ ─────────────────────────────────────────────────────────────────────────, 0⎟
↪                                                                             ⎟
↪                                                                             ⎟
↪                                                                             ⎠

In [34]: limit(F_int, u, oo)
Out[34]: 0
```

</details>

However, even at present, the correction term is not applied in the generic symbolic case (there are no arctangent terms, so the heuristic described above is not triggered). Therefore, I think that this correction term could simply be applied only when we are certain that it is valid (for example, when no symbols are present and under suitable conditions, otherwise, we c return an antiderivative that is valid locally).

In the end, the main purpose of the correction term is to correct jumps when evaluating definite integrals with known bounds. It is simply impossible to compute the correct correction in the generic symbolic case.

Therefore, to summarize, I think it would be useful to move the handling of trigonometric functions of this kind from `heurisch` to `manualintegrate` until the Risch algorithm is complete.

This would lead to faster output, correct result (as in the previous example, `f = 1/(sqrt(2) + cos(x))`) and a larger number of functions for which an antiderivative can be found. It would also move a heuristic from `Integral.doit()` to a correction applied at the point where the problem is introduced, making the correction more precise as well: it would assume that `x` is real, without imposing restrictions on the real domain of `coeff`.

The assumption that `x` is real should not cause problems for definite integrals, since, when the integration bounds are real, `x` is replaced by a real dummy variable.

In the case where `x` is complex, I think it is nevertheless more correct to return the local antiderivative without applying the correction.
