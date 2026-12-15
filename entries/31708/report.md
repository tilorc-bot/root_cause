`srepr` spells the constructor of `b = AccumBounds(-1, 1)` as `AccumulationBounds`, its Python class name. Only the alias `AccumBounds` is available after `from sympy import *`. Python raises `NameError` on the printed call. SymPy's string parser instead constructs an undefined function with the same arguments, silently changing the expression.

## How the name is chosen

In `sympy/calculus/accumulationbounds.py` (15, 798) the two names refer to one class.

```python
class AccumulationBounds(Expr):
    ...
AccumBounds = AccumulationBounds
```

`sympy/__init__.py` imports `AccumBounds` at line 239 and lists it in `__all__` at 488. I built a fresh dictionary with `exec("from sympy import *", public)`. Looking up every key whose value was `type(b)` gave just `['AccumBounds']`.

`srepr` in `sympy/printing/repr.py:337–339` calls `ReprPrinter(settings).doprint(expr)`. After checking for the object's printing hook, `Printer._print` in `sympy/printing/printer.py:341–347` searches the class hierarchy.

```python
for cls in classes:
    printmethodname = '_print_' + cls.__name__
    printmethod = getattr(self, printmethodname, None)
    if printmethod is not None:
        return printmethod(expr, **kwargs)
# Unknown object, fall back to the emptyPrinter.
return self.emptyPrinter(expr)
```

I checked the method resolution orders of `AccumulationBounds`, `ExprCondPair` and `FourierSeries` on master (`3de2294ddc`). None had a matching printer method, `_sympyrepr` or `__srepr__`. Tracing the recorded script with `sys.settrace` showed all ten failures reaching this branch of `ReprPrinter.emptyPrinter` in `sympy/printing/repr.py:41–45` for the affected object.

```python
elif hasattr(expr, "args") and hasattr(expr.args, "__iter__"):
    l = []
    for o in expr.args:
        l.append(self._print(o))
    return expr.__class__.__name__ + '(%s)' % ', '.join(l)
```

The recursive calls preserve the endpoints. The final line uses the class name without checking its binding. `StrPrinter._print_AccumulationBounds` in `sympy/printing/str.py:277–279` explicitly uses the alias.

```python
return "AccumBounds(%s, %s)" % (self._print(i.min),
                                self._print(i.max))
```

### When the bounds began taking this path

I profiled `srepr(AccumBounds(-1, 1))` on both sides of commit `5229f38c85`. Its only functional change was the base class, from `AtomicExpr` to `Expr`. On its parent `d6a1438afd`, `ReprPrinter._print_AtomicExpr` called `return str(expr)` (also visible on master at `repr.py:124–125`). The output was `AccumBounds(-1, 1)` and both `eval` and `S` reconstructed the bounds. At `5229f38c85` the trace switched to `emptyPrinter`, yielding `AccumulationBounds(Integer(-1), Integer(1))` and both failures. The `str` output stayed the same.

## Why the checks differ

`S` calls `sympify` (`sympy/core/singleton.py:168–171`), which passes strings to `parse_expr` (`sympy/core/sympify.py:507`). In `sympy/parsing/sympy_parser.py:1054–1056` the default globals start with `exec('from sympy import *', global_dict)`. The standard transformation `auto_symbol` keeps known constructors (568–572). For an unbound name it emits these tokens (574–579).

```python
result.extend([
    (NAME, 'Symbol' if nextTokVal != '(' else 'Function'),
    (OP, '('),
    (NAME, repr(str(name))),
    (OP, ')'),
])
```

I recorded the code passed to `eval_expr` and repeated the evaluations with unchanged strings, adding one class binding to the evaluation dictionary or to `S(..., locals=...)` at a time.

### AccumBounds and the sine limit

The six failing `AccumBounds` checks and two failing `limit` checks all involve the same class. The limit itself equalled `b`.

| Check | Observed result |
| --- | --- |
| Public constructor lookup | `public.get('AccumulationBounds')` returned `None`. |
| Three evaluations of `srepr` | `NameError` for the integer bounds, the symbolic and infinite endpoints, and the limit result. |
| Three parses with `S` | The direct and limit results became undefined function applications. In the tuple the same substitution occurred at the second element. |
| Second `srepr` after parsing | `Function('AccumulationBounds')(Integer(-1), Integer(1))` |

For `q = S(srepr(b))`, both `isinstance(q, AppliedUndef)` and `q.args == b.args` were true, while `q.func is b.func` was false. The changed constructor explains the inequality. It also triggers `ReprPrinter._print_FunctionClass` in `sympy/printing/repr.py:112–114`.

```python
if issubclass(expr, AppliedUndef):
    return 'Function(%r)' % (expr.__name__)
```

Binding `AccumulationBounds` to `type(b)` restored both round trips for all four inputs. The `S(str(b))` trace already showed the public constructor `AccumBounds`. Two more controls passed. `Interval` reached the same fallback but its class name was public. `AccumBounds(1, 1)` returned the endpoint at `accumulationbounds.py:197–198`, printing as `Integer(1)`.

### Piecewise and FourierSeries

Neither `ExprCondPair` nor `FourierSeries` had a binding under any spelling in the import dictionary. The related public entries in `sympy/__init__.py:338,354` are the function `fourier_series` and the class `Piecewise`.

- **`Piecewise: eval of srepr`** failed at the nested `ExprCondPair(...)` calls. Binding only `ExprCondPair` restored evaluation.
- **`FourierSeries: eval of srepr`** failed at the outer `FourierSeries(...)` call. The explicit sine series contained no `Piecewise`, and binding only `sympy.series.fourier.FourierSeries` restored evaluation.

The `Piecewise` check with `S` passed even though parsing a single pair produced an `AppliedUndef`. Tracing the full parse showed two such objects entering `Piecewise.__new__` in `sympy/functions/elementary/piecewise.py:179`.

```python
pair: ExprCondPair = ExprCondPair(*getattr(ec, 'args', ec))
```

The constructor rebuilds `ExprCondPair` instances from the arguments, so the completed expression compares equal. With Python `eval`, name lookup fails before `Piecewise` runs.

## Related issues

I searched the mirrored SymPy issue titles, bodies and comments for the class names and aliases, `srepr`, `ReprPrinter`, reconstruction, namespace errors and calls to `eval` or `S`. I compared the printed names, the dispatch paths and the effect of supplying the missing bindings.

### Duplicate

**#30844**, the “Not evaluable” bullet in the `srepr` section, explicitly lists `AccumulationBounds` and `ExprCondPair` in `Piecewise`. Running the direct bounds example and `Piecewise((10, Eq(x, 0)), (12, True))` gave the two named failures at the same fallback line. Each disappeared with its own binding. This is an exact overlap for those items. The bullet does not mention `FourierSeries`.

### Same cause on other inputs

- **#8467.** On `bf7bb48ede` (November 2014), I made `B = MatrixSymbol('A', 2, 2).as_explicit().as_mutable()` and set `B[0] = 6`. The fallback emitted `MatrixElement(...)`. `S(srepr(B))` contained undefined functions lacking `.parent`, reproducing the reported `AttributeError` on display. Supplying `MatrixElement` alone restored equality.
- **#30900**, the revisit of #8467. On master the same matrix produced undefined `Str` and `MatrixElement` calls. Supplying `Str` left only the latter, and supplying both restored equality. For the report's bare `MatrixSymbol('A', 2, 2)`, only `Str` was needed. `Str` has its own printer (`repr.py:220–221`), but the same `auto_symbol` branch converts the unavailable name. `MatrixElement` also shares the exact printer fallback.
- **#30902**, item 34. For two 2 × 2 matrix symbols, `Derivative(X*Y, X, evaluate=False)` reached line 45 for `ArrayDerivative`. Evaluation raised `NameError` for that name, then for `Str` after binding just the first. With both, evaluation reproduced the derivative. The separate `Str` problem mentioned in the follow-up does not account for the outer failure.
- **#10672**, original item 2. At `0a15782f20` (February 2016), profiling `srepr(S.Integers)` showed `emptyPrinter` emitting `Integers()`. The missing name caused `NameError`. Supplying the class from `sympy.sets.fancysets` restored equality. This predates the later complaint about calling an exported singleton. Master prints `Integers` and passes.
- **#4447**, comment 36991675 about singletons. I ran the historical printer modules from `00c9594a57` against present-day constants. The fallback emitted `Pi()`, `Exp1()`, `ImaginaryUnit()` and `ComplexInfinity()`. All four failed lookup and evaluated correctly with their classes supplied. The 2011 core exports likewise used `pi`, `E`, `I` and `zoo`. Repeating with the printer from `6817dd0c25` produced those public names. This comparison covers the printer mechanism only. The original `python()` example about halves uses a different printer.

These reports concern distinct constructors. Resolving any one name leaves the others unresolved.

### Candidates excluded and limits

- **#13158** concerned the same bounds. On `ac4a4b24b5`, both printers gave `<-1, 1>`, invalid syntax. At `61bd1caa08`, both gave executable `AccumBounds(-1, 1)`. Both traces used `_print_AtomicExpr` and hence `str`. The unavailable class name appeared later.
- **#5520** already printed explicit `Function('Piecewise')` and `Function('ExprCondPair')` calls before parsing. **#12676** printed a reference to a user variable, `e.i`. Neither emitted a bare missing constructor through this fallback.
- **#10035** and **#13232** concern the set `str` syntax. **#11847** lost dummy identity. **#17663** reached the tensor constructor and failed its symmetry assertion. **#16074** requests qualified output under a different import convention. **#22666** proposes general reconstruction tests.
- **#22704** uses `srepr` to describe a substitution problem. **#31282** uses it to inspect an order term. Neither reports a reconstruction failure.
- **#22654** discusses printer coverage and formatting. **#22939** asks for array constructors in `str`. **#10007** loses unevaluated structure, **#15938** loses assumptions and **#19644** loses polynomial domain information. In those three cases the constructor is available.
- **#21943**, **#24480** and **#28252** concern argument order. **#10259** concerns Python's former argument count limit. **#15037** and **#26663** concern names in code generated by `lambdify`.

I used isolated source snapshots under `/work/scratch`. The 2014–2017 runs used compatibility shims for Python APIs removed by Python 3.13. For #4447 I adapted imports and `iteritems` in the isolated Python 2 printer modules and did not run the 2011 parser. I did not search mpmath, discussions or external attachments, audit every SymPy class or run the full test suite.
