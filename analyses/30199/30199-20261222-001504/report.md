`SciPyPrinter` writes `lowergamma`, `uppergamma`, `betainc` and `betainc_regularized` as a bare product or difference, while the code that prints the surrounding expression decides on parentheses from the SymPy class, which says "function call". So no parentheses are added, and the outer operator applies to only part of the text.

## What goes wrong

When a printer puts an operand inside a product or a power, it calls `StrPrinter.parenthesize` (`sympy/printing/str.py:44`):

```python
prec = self._mod_precedence if isinstance(item, Mod) else precedence(item)
if prec < level or (not strict and prec <= level):
    return "(%s)" % self._print(item)
else:
    return self._print(item)
```

`precedence(item)` looks at the expression, never at the printed text. All four classes get their value from `Function` in `PRECEDENCE_VALUES` (`sympy/printing/precedence.py`): `PRECEDENCE["Func"]`, 70. That is above `Mul` (50) and `Pow` (60), so no parentheses are added. This is right only if the text is a single call or is already enclosed.

## Where

`sympy/printing/numpy.py`, class `SciPyPrinter`, four methods whose text is neither:

```python
def _print_lowergamma(self, expr):           # line 392
    return "{0}({2})*{1}({2}, {3})".format(
def _print_uppergamma(self, expr):           # line 399
    return "{0}({2})*{1}({2}, {3})".format(
def _print_betainc(self, expr):              # line 406
    return f"({betainc}(...) - {betainc}(...)) \
        * {beta}({args[0]}, {args[1]})"      # arguments shortened here
def _print_betainc_regularized(self, expr):  # line 413
    return "{0}({1}, {2}, {4}) - {0}({1}, {2}, {3})".format(
```

`_print_betainc` encloses the difference but not the whole product.

The four failing checks have this one cause, each through its own method:

| Check | Method | Printed at the level of |
|---|---|---|
| `minimal repro: x over betainc` | `_print_betainc` | `Mul` (denominator) |
| `lowergamma: reciprocal` | `_print_lowergamma` | `Pow` |
| `uppergamma: square` | `_print_uppergamma` | `Pow` |
| `betainc_regularized: reciprocal` | `_print_betainc_regularized` | `Pow` |

The generic path does not have this fault. When `CodePrinter._print_Function` (`sympy/printing/codeprinter.py:438`) rewrites a function the printer does not know, it encloses the result:

```python
return '(' + self._print(expr.rewrite(target_f)) + ')'
```

A class with its own `_print_<name>` method never reaches that line.

The strings are as old as the support for these functions: `lowergamma` and `uppergamma` in `f627490099` (2019), `betainc` and `betainc_regularized` in `878a5f607a` (2021). Commit `8406514a53` only moved them to `numpy.py`. The existing tests did not catch it. `test_betainc_scipy` and `test_betainc_regularized_scipy` evaluate the bare functions, and `test_issue_16535_16536` in `test_pycode.py` compares the bare strings without parentheses.

## How I know

All on master, `3de2294ddc`. The patches below were made at run time, as experiments.

1. **Trace.** I logged every `parenthesize` call for the four functions. Each had precedence 70 against a level of 50 or 60 and returned bare text, for example `lowergamma: precedence 70, level 60 -> gamma(a)*gammainc(a, x)`, which became `gamma(a)*gammainc(a, x)**(-1.0)`.
2. **Change only the text.** I enclosed the string returned by one method at a time. Each time exactly that function's check passed and the other three still failed. With all four enclosed, all 9 checks passed.
3. **Change only the precedence.** I left the four methods alone and made the classes report the precedence of their text (`Mul` for three, `Add` for `betainc_regularized`). All 9 checks passed; undoing it brought the four failures back.
4. **Other printers.** `MpmathPrinter` prints a single call for each function, and `OctaveCodePrinter` prints `(gammainc(x, a).*gamma(a))`, already enclosed. Neither misprints the expressions tested. (Octave does not support the `betainc` functions.)

Experiments 2 and 3 change opposite sides of the mismatch and each is enough by itself, so the cause is the mismatch, not the formulas, the arguments or `lambdify`.

The same mismatch shows in contexts the issue does not list: `1 - betainc_regularized(2, 3, y, x)` prints as `1 - betainc(2, 3, x) - betainc(2, 3, y)`. A plain product such as `x*lowergamma(a, x)` comes out right, because multiplication is associative.

## What I did not check

- Real SciPy and NumPy: neither is installed here. The generated code ran with mpmath versions of the SciPy functions.
- Every other `_print_*` method in the code printers. I looked at those of `SciPyPrinter` and the ones named under `Related issues`.
- Subclasses of `SciPyPrinter` outside SymPy.

## Related issues

Candidates, in `cause.json`: #27655 and one item of #30844.

- **#27655** (`harmonic`): `_print_harmonic` returns the text of a rewritten sum with nothing around it. `5*harmonic(x)` prints as `5*euler_gamma + polygamma(0, x + 1)` and gives 4.142 at 3 instead of 9.167. Enclosing that method's text corrects the printed expression. It is the same mechanism in the same class but a different method, so it is not a duplicate: neither issue goes away when only the other's methods change. `_print_bernoulli` has the fault too: `bernoulli(n)**2` with `n` positive gives -0.0139 at 2 instead of 0.0278.
- **#30844** (a review listing about 230 printer findings): one item, under the Python family, is this bug for the same four functions. The rest of that issue is separate.

The open pull request #31562, for #27655, also names these four functions and describes the same cause. I read it during the search; the experiments above are my own.

Considered and rejected:

- **#26771** (`n/binomial(m, n)` with NumPy): the same symptom, but `binomial` goes through the generic rewrite in `CodePrinter._print_Function`. It prints correctly on master.
- **#27235** (`sech(x)**2`): the same generic path, fixed by #25514. It prints correctly on master.
- **#30389** (`-2*Mod(p, q)`): `Mod` really is printed as an operator, and the fault was in the level used for it. `pycode` prints it correctly on master.
- **#30507** (`fcode` of a function folded to a negative number): also text that does not match the class's precedence, but it arises from numeric folding in the Fortran output. The issue is closed and its example prints without the sign error on master.
- **#28418** (Rust `TypeCast`): also a print method that does not enclose its text, but it is a different class in a different printer, and the missing parentheses are around the operand of the cast. I judged this from the issue text.
- **#28776** (Rust drops parentheses): an ordinary product of sums, with no function involved. Judged from the text.
- **#16536**, **#16535**, **#15134**, **#16533**: about these functions being unsupported or wrongly scaled, not about parentheses.
- **#25845** (`expint` cannot be lambdified): a missing function, not a precedence error.
- **#18824** (constant times a dot product): a `.dot` call on a scalar, not a precedence error.
- **#16882** (fractions in C code): inconsistent but equivalent parentheses.

The search was by keyword over the issue and pull request text: SciPy with the names of these functions, code printing with "parenthesis", "precedence" and similar words, and special functions with `lambdify`. I read the titles of all the matches but opened only the likely ones. I did not search the discussions or the mpmath tracker, and a report that shows only a wrong number, without naming a function or parentheses, would have been missed.
