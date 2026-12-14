# 30486: Lark LaTeX parser: silent _ambig trees, wrong results and rejected inputs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30486](https://github.com/sympy/sympy/issues/30486) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-11 |
| **Updated** | 2026-09-18 |

## Body

> **AI-generated:** this issue was written by an AI model, **Claude Opus 5** (`claude-opus-5`, running in Claude Code). It is based on running `parse_latex_lark` on about 190 inputs. It was posted at the request of @Upabjojr.

Reproduced on master (a23073ee51) with lark 1.3.1. #30477 removes the function-argument ambiguities of #25962 and #28404. Everything below also fails on the #30477 branch.

### Wrong results returned without an error

- [ ] Ambiguous inputs return a raw `lark.Tree('_ambig', [...])` instead of a SymPy object or a `LaTeXParsingError` (see #25482):
  - [ ] `\sin x^2`, `\sin(x)^2`, `\ln(x)^2`, `\exp(x)^2`: `sin(x**2)` or `sin(x)**2`
  - [ ] `\sin x!`, `\sin(x)!`, `\cos 30^\circ`
  - [ ] `\sum_{n=1}^N n + 1`, `\lim_{x \to \infty} x + 1`, `\lim_{x \to 0} x \cdot 2`, `\lim_{x\to 0^+} 1/x`, `\lim_{n \to \infty} (1 + 1/n)^n`: where the body ends
  - [ ] `f'(x)`, `\theta(t)`, `\int_a^b f(x) dx`, `\frac{d}{dx} f(x)`: function application or product
- [ ] `b d e` gives `b*(d, e)` and `a b c d e f g h` gives `a*b*c*(d, e*f*g*h)`. The special case for the differential `d` in `TransformToSymPyExpr.adjacent_expressions` returns a tuple, which ends up inside `Mul` (a `SymPyDeprecationWarning` about non-Expr args is shown)
- [ ] `\frac{dy}{dx}` returns the Python tuple `('derivative', x)`
- [ ] A parenthesized function argument absorbs the next factor: `\sin(x) y` gives `sin(x*y)`; the same happens with `\sin(x)(y)`, `\sin (x) (y+1)`, `\ln(x) y`, `\exp(x) y`, `\sin\left(x\right) y`
- [ ] `f^{-1}(x)` gives `x/f`

### Internal errors

- [ ] `\frac{d^2}{dx^2} x^3` raises `lark.exceptions.VisitError`
- [ ] `\sin x dx` raises `lark.exceptions.VisitError`

### Rejected inputs

- [ ] Implicit multiplication after a root, an absolute value, a factorial or a group:
  - [ ] `\sqrt{2} x`
  - [ ] `|x| y`, `|x|y|z|`
  - [ ] `x!y`
  - [ ] `(a+b)\sin x`, `(a+b)\sqrt{2}`, `(a+b)\frac{1}{2}`, `(a+b)2`, `(a+b)x^2`
  - [ ] `x [y]`
  - [ ] product of two matrices: `\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}`
- [ ] Brackets on their own: `[x]`, `\left[ x \right]`, `\{x\}` (they only work as part of a product, e.g. `[x] y`)
- [ ] Subscripts: `x_{10}` (only one digit is accepted inside the braces), `x_{1a}`, `x_{i,j}`, `a_{n+1}`, `x^2_1`
- [ ] Greek letters missing from `greek_symbols.lark`: `\pi`, `\sigma`, `\iota` and all the uppercase letters (`\Gamma`, `\Omega`, ...)
- [ ] Sign after a binary operator: `a+-b`, `a - -b`
- [ ] Chained relations: `a = b = c`, `x < y < z`
- [ ] Non-atomic limits of sums: `\sum_{i=-1}^{1} i`
- [ ] Arguments without braces: `\sqrt x`, `\sqrt2`, `\binom nk` (`\frac12` works)
- [ ] Powers of `\ln`, `\log`, `\exp`: `\ln^2 x`, `\log^2 x`, `\exp^2 x` (`\sin^2 x` works)
- [ ] `.5`, `\mathrm{e}`

🤖 Generated with [Claude Code](https://claude.com/claude-code)

