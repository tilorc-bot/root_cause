# Why the printed bounds cannot be reconstructed

At SymPy `3de2294ddc`, nine failures come from one mismatch. The object constructed by `AccumBounds(-1, 1)` has the class name `AccumulationBounds`. The fallback in `srepr` uses that name as a callable, but the default import environment exposes the class only as `AccumBounds`. The two remaining failures involve the same fallback and two independently missing names.

## Printer dispatch and the regression

In `sympy/calculus/accumulationbounds.py` (15, 798) the class and alias are defined separately.

```python
class AccumulationBounds(Expr):
    ...
AccumBounds = AccumulationBounds
```

`sympy/calculus/__init__.py:11` imports `from .accumulationbounds import AccumBounds`. The top-level import and `__all__` in `sympy/__init__.py:239,488` also use that spelling. I executed `from sympy import *` in a fresh dictionary and verified that `env['AccumBounds'] is type(b)` for the bounds above, while `'AccumulationBounds' in env` was false.

`srepr` calls `ReprPrinter(settings).doprint(expr)` in `sympy/printing/repr.py:337–339`. After checking for an object hook, `Printer._print` in `sympy/printing/printer.py:341–347` searches the class hierarchy.

```python
for cls in classes:
    printmethodname = '_print_' + cls.__name__
    printmethod = getattr(self, printmethodname, None)
    if printmethod is not None:
        return printmethod(expr, **kwargs)
# Unknown object, fall back to the emptyPrinter.
return self.emptyPrinter(expr)
```

No hook or matching method handles these bounds. In `sympy/printing/repr.py:41–45`, `ReprPrinter.emptyPrinter` recursively prints the arguments and takes the constructor name directly from the class.

```python
elif hasattr(expr, "args") and hasattr(expr.args, "__iter__"):
    l = []
    for o in expr.args:
        l.append(self._print(o))
    return expr.__class__.__name__ + '(%s)' % ', '.join(l)
```

I traced returns with `sys.setprofile` on clean master. This branch produced `AccumulationBounds(Integer(-1), Integer(1))`. In contrast, `StrPrinter._print_AccumulationBounds` in `sympy/printing/str.py:277–279` explicitly uses the alias.

```python
return "AccumBounds(%s, %s)" % (self._print(i.min),
                                self._print(i.max))
```

I ran the same input on both sides of commit `5229f38c85` using a logging `ReprPrinter` subclass. The only source change was the base class and its import. On parent `d6a1438afd`, the bounds inherited from `AtomicExpr` and reached `_print_AtomicExpr` (`return str(expr)`, still at `repr.py:124–125`). Both `eval` and `S` reconstructed the bounds from `AccumBounds(-1, 1)`. With the change to `Expr`, dispatch reached `emptyPrinter`, `eval` raised `NameError` and the result of `S` compared unequal. The ordinary string stayed the same.

## Why the two readers disagree

Python looks up the constructor before calling it. The missing binding explains the failed constructor lookup and the `NameError` checks. For strings, `SingletonRegistry.__call__` (`sympy/core/singleton.py:168–171`) calls `sympify`, which invokes `parse_expr` with the standard transformations (`sympy/core/sympify.py:498–507`). In `sympy/parsing/sympy_parser.py`, `parse_expr` initializes its globals at lines 1054–1056.

```python
if global_dict is None:
    global_dict = {}
    exec('from sympy import *', global_dict)
```

The standard transformation `auto_symbol` retains known callables. For an unknown name followed by `(`, lines 574–579 emit a call to `Function`.

```python
result.extend([
    (NAME, 'Symbol' if nextTokVal != '(' else 'Function'),
    (OP, '('),
    (NAME, repr(str(name))),
    (OP, ')'),
])
```

I captured the return of `stringify_expr` during `S(srepr(b))`. It began with `Function ('AccumulationBounds' )(`. The parsed object was an `AppliedUndef` with the original endpoint arguments. Printing it again reached `ReprPrinter._print_FunctionClass` (`repr.py:112–114`), which emits `return 'Function(%r)' % (expr.__name__)` for this type. That accounts for both unequal objects and changed text.

## Checks and controls

I reran the recorded script against `/opt/sympy-git` and got 11 failures in 20 checks. For each failing expression I repeated the evaluation with the printed text unchanged, adding only the indicated class binding to a copy of the star-import dictionary. For `S` I supplied the binding through `locals`.

| Failing checks | Observation |
| --- | --- |
| Constructor lookup, direct `eval`, direct `S` and reprinting after `S` (4) | Binding `AccumulationBounds` to `type(b)` restored both readers. Independently, changing only the name in the test string to `AccumBounds` also restored both. |
| `eval` of the limit result (1) | `limit(sin(1/x), x, 0)` already equalled `b` and produced the identical fallback string. The same binding sufficed. |
| `eval` and `S` for the unbounded interval with rational endpoint and for the tuple (4) | The trace showed the same constructor at the root and inside `Tuple`, respectively. The same binding restored all four comparisons. |
| `eval` of `Piecewise` (1) | The outer `_print_Function` (repr.py:100–103) printed `Piecewise`, but both branches went through `emptyPrinter` as `ExprCondPair(...)`. Binding only `ExprCondPair` restored equality. |
| `eval` of `FourierSeries` (1) | The zero series went through `emptyPrinter` as `FourierSeries(...)`. Its coefficients contain no `Piecewise`. Binding only `FourierSeries` restored equality. |

The last two classes are defined in `sympy/functions/elementary/piecewise.py:30` and `sympy/series/fourier.py:128`. I checked that the star import provides `Piecewise` and `fourier_series` (`sympy/__init__.py:354,338`) and omits both printed class names. For the passing `S` check, I observed two `AppliedUndef` inputs to `Piecewise.__new__`. At `piecewise.py:179` it rebuilds each pair from its arguments, discarding the temporary function.

```python
pair: ExprCondPair = ExprCondPair(*getattr(ec, 'args', ec))
```

The other controls distinguish this failure from a general problem with recursion or numbers. Equal endpoints return the endpoint itself (`if max == min: return max` in `accumulationbounds.py:197–198`), so the printer only saw `Integer(1)`. An ordinary `Interval` reached the same fallback but its name resolved. Both readers succeeded on both controls. The two `str` checks and the explicit binding check also passed.

## Related issues

I searched the SymPy and mpmath issue bodies and comments for `srepr`, printer hooks, the affected class names and terms for failed reconstruction, missing names and undefined functions. I counted cases where the same `emptyPrinter` branch emitted a class name absent from the relevant import environment. Only #30844 explicitly reports the current bounds failure.

- **#30844, srepr section.** The unevaluable-names list explicitly includes `AccumulationBounds` and `ExprCondPair`. The traces above reproduce both. I also traced the matrix example below, `ComplexRegion(Interval(0, 1)*Interval(0, pi))` with and without `polar=True`, `Class()` from categories and `Normal('X', 0, 1).pspace`. The fallback emitted `MatrixElement`, `PolarComplexRegion`, `CartesianComplexRegion`, `Class` and `SingleContinuousPSpace`. Each raised `NameError`. Binding the missing types restored equality, including `NormalDistribution` for the probability space and `Str` for the matrix.
- **#8467 and the MatrixElement observation in #30900.** I used `A = MatrixSymbol('A', 2, 2)`, made `B = A.as_explicit().as_mutable()` and set `B[0] = 6`. At `bf7bb48ede` the fallback printed `MatrixElement`. After `S(srepr(B))`, entry 1 was an undefined function without `.parent`, reproducing the reported display error. Supplying `MatrixElement` alone restored equality. On master, with `Str` supplied, three undefined `MatrixElement` applications remained until I bound that class too. The standalone `MatrixSymbol` example in #30900 only needs `Str`, which has its own printer (`repr.py:220–221`). I excluded that part.
- **#30902, item 34.** With two 2×2 matrix symbols, `Derivative(X*Y, X, evaluate=False)` reached the fallback as `ArrayDerivative`. Even with `Str` bound, `eval` raised `NameError` and `S` produced an undefined `ArrayDerivative`. Adding that class restored both comparisons.
- **#10672, original item 2.** At `0a15782f20`, tracing `srepr(S.Integers)` showed the fallback returning `Integers()`. Evaluation raised `NameError` and succeeded with `Integers=type(S.Integers)`. The later comment describes a different state with an instance bound to that name. On master `srepr` gives `Integers` and evaluation succeeds.
- **#4447, comment 36991675.** I ran the isolated `Printer` and `ReprPrinter` class definitions from `8001f1d304` on the master checkout's singletons. The fallback gave `Pi()`, `Exp1()`, `ImaginaryUnit()` and `ComplexInfinity()`. Each raised `NameError` and evaluated correctly with its class bound. I verified the same class names and public aliases `pi`, `E`, `I`, `zoo` in that checkout's `core/numbers.py` and `core/__init__.py`. The original half-power example used a different printer. The other three names (`GoldenRatio`, `Catalan` and `EulerGamma`) resolved to non-callable instances in the replay.

### Candidates excluded

- **#13158** establishes the expected behavior. At `3b9dcbc9e6` I reproduced `<-1, 1>` through `_print_AtomicExpr` and the old string printer. Evaluation failed at syntax parsing, before any name lookup.
- **#5520** shows explicit `Function('Piecewise')` and `Function('ExprCondPair')` in the original output. No missing bare constructor is needed for that failure.
- **#12676** and **#22666** discuss `e.i` or `C.i`, which require a previously created coordinate system. **#16074** requests qualified names even for constructors already available by star import.
- **#16430** concerns dispatch to `_print_Mul` for `MatMul`. **#17663** reaches a tensor constructor and fails its rank assertion. **#11847** loses dummy identity. **#19644** loses polynomial domain information. None depends on an unbound fallback name.
- **#9926** fails while reading symbol assumptions, **#15938** omits function assumptions, and **#19329** prints container elements without their constructors. **#10007** concerns re-evaluation and **#21943** concerns argument ordering. None shows an unknown constructor.
- **#16769** mentions Fourier series in a list of test failures from changing dictionary conversion. **#31282** reports bounds arithmetic and series expansion problems. Neither reports a failure to read the printed forms.
- **#22310** discusses the bounds class hierarchy and reconstruction through `.func`. **#22654** surveys formatting, and **#22704** supplies an `ArrayDerivative` string to illustrate a substitution problem. These reports do not establish a failure of name resolution.

### Limits of the investigation

I used scratch checkouts for historical comparisons, with Python 3.13 compatibility aliases for removed standard-library APIs where needed. For #4447 I did not run the full Python 2 package or its parser. I did not run the full SymPy suite, exhaustively test every class or every finding in the review issues, or search external attachments, discussions or unmirrored review comments. Pull requests were excluded from the issue matches.
