# Why iteration loses the symbolic tuple interface

On SymPy master `3de2294ddc`, both set iterators expose the Python tuples produced by the general-purpose Cartesian product generator. The coordinates are already SymPy objects, including the disjoint union's integer tags. The enclosing Python tuple has no `subs`, `free_symbols` or `atoms`. Each exception occurs on attribute lookup, before SymPy can operate on any coordinate.

## Where the tuples come from

In `sympy/utilities/iterables.py`, `iproduct` (307–315) builds Python tuples for one or more inputs. The two-input case delegates to `_iproduct2` (270), which executes `yield (elems1[n-m], elems2[m])`.

```python
    elif len(iterables) == 1:
        for e in iterables[0]:
            yield (e,)
    elif len(iterables) == 2:
        yield from _iproduct2(*iterables)
    else:
        first, others = iterables[0], iterables[1:]
        for ef, eo in _iproduct2(first, iproduct(*others)):
            yield (ef,) + eo
```

Two independent callers in `sympy/sets/sets.py` pass these objects through unchanged.

* **`ProductSet.__iter__` (1019)** returns the generator directly with `return iproduct(*self.sets)`. For a nested product the inner iterator supplies a Python tuple as the first coordinate of another Python tuple. The nesting is correct at both levels.
* **`DisjointUnion.__iter__` (2416–2420)** calls `iproduct` itself for each summand. The union of finite sets in the report never calls `ProductSet.__iter__`. The `roundrobin` helper in `sympy/utilities/iterables.py` (3092) interleaves the streams with `yield nxt()`.

```python
            iters = []
            for i, s in enumerate(self.sets):
                iters.append(iproduct(s, {Integer(i)}))

            return iter(roundrobin(*iters))
```

Other operations take different paths. In `sets.py`, `Set.__contains__` (852) runs `other = _sympify(other)` before testing membership. `FiniteSet.__new__` (2024, 2029) runs `args = list(map(sympify, args))`, and `FiniteSet.__iter__` (2050) returns `iter(self.args)`. Even `ProductSet()` takes this path because `ProductSet.__new__` (933) executes `return FiniteSet(())`. In `sympy/core/containers.py` (183), `_sympy_converter[tuple] = lambda tup: Tuple(*tup)` converts Python tuples into instances of the `Basic` subclass `Tuple` (22). Its constructor sympifies the components by default (53–56). Its equality and hash methods use `return self.args == other` for non-Basic operands and `return hash(self.args)` (102, 110), so value comparisons alone can miss the type difference.

## Evidence and scope

I wrapped the `iproduct` and `roundrobin` names in `sympy.sets.sets` with generators that recorded each object and yielded it unchanged. I compared those objects by identity (`is`) with the results of iteration on the examples in `repro.py`.

* Both product pairs were the exact objects yielded by `iproduct`. Both union pairs were identical to the objects recorded at **both** stages. All four pairs passed membership in their originating set. All lacked the three symbolic attributes.
* For `((x, 1), 3)`, the inner pair and outer pair matched successive outputs from the two product calls. Sympifying the outer value gave two levels of `Tuple` and `subs(x, 3)` returned `((3, 1), 3)`. The second pair behaved analogously.
* The unary, numeric and repeated-summand cases also retained the generator's objects. Iterating the already constructed `FiniteSet(*product)`, `FiniteSet(*union)` and nullary product yielded symbolic tuples without calling either helper.

I then ran the unchanged `repro.py` four times with `runpy`. For each selected class I temporarily applied `sympify` to each result of its original iterator in memory. The inputs, generator and symbolic operations stayed the same.

| Iterator output sympified | Failures out of 40 |
| --- | --- |
| Neither | 14 |
| ProductSet only | 5, all disjoint union |
| DisjointUnion only | 9, all product |
| Both | 0 |

The nine product failures are `product element types`, `product subs`, `product free_symbols`, `product atoms`, `nested product outer types`, `nested product inner types`, `nested product subs`, `unary product type` and `numeric product types`. The five union failures are `disjoint union element types`, `disjoint union subs`, `disjoint union free_symbols`, `disjoint union atoms` and `repeated summand subs`.

I did not test static type checking, performance, older releases or the full SymPy suite.

## Related issues

I found no other issue with evidence of this cause. I searched open and closed SymPy issues and comments for the class names, Cartesian products, `iproduct`, set iteration, Python versus SymPy tuples and missing tuple attributes. I also searched the mpmath copy for the class and generator names. PR #31347 refers directly to this report and is excluded as a pull request.

I recorded calls and yields of both set iterators while running the following nearby examples on master.

* **#17157** reported a hang consuming infinite input. Taking five elements from `ProductSet(S.Integers)` promptly gave `(0,), (1,), (-1,), (2,), (-2,)`. The type defect is visible, but that issue concerned whether iteration starts.
* **#23272** reached the unary product through `ImageSet(..., ConditionSet(...)).count_ops()`. The non-iterable `ConditionSet` raised `TypeError` before the first yield. Directly advancing the image iterator reproduced that sequence.
* **#19378** compared a finite product with the explicit set of its four pairs. Both subset tests and simplified equality returned true even with Python tuples. The reported exception concerned `Complement.equals`.
* **#17458, #17585 and #19796** concern arity, nesting and equality. The membership tests for arities 0–9 and the nested pair passed, and `S.Reals**1 == S.Reals` was false. None called either iterator.
* **#31288 A6 and A7** gave `False` for the product subset test and `False` for disjoint union membership with a symbolic integer index, both without calling either iterator. A7 already supplies a SymPy `Tuple`.
* **#8346** concerned missing `evalf` on a SymPy `Tuple`. The explicit `FiniteSet((1, 2, 3))` contained that type and evaluated successfully. **#16878** involved tuple-valued image construction and subset testing. Construction succeeded and the subset result was `None`. Neither example used these iterators.
* **#16362** concerned undecidable membership in intersections. Both examples raised `TypeError` without either iterator.

I ruled out the following matches from their descriptions and traces.

* **#5523 and #18833** proposed the two set classes. **#12982, #17267 and #25128** concern constructing a symbolic power of a set. **#16982** concerns the truth value returned by membership.
* **#17455** concerns how a lambda binds to image set arguments. **#10287** indexes an empty solver result. The `as_coeff_Mul` exceptions in **#18505 and #24269** occurred on a whole `ProductSet`. **#20563** discusses converting membership to a relational expression for `lambdify`.
* **#26375** concerns traversal of supplied Python containers. The missing-attribute errors in **#3878 and #4196** involve polynomials, **#3916, #4117 and #4155** involve integrals, **#4191** involves a sum inside a limit, and **#8012** passes a tuple of equations to `dsolve`. None traces a tuple to either set iterator.

I did not rerun those historical traces, search external links or inspect every solver report that might use a product indirectly.
