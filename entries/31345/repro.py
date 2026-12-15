"""Check the values and symbolic interface of iterated set elements."""

from sympy import (
    Basic, DisjointUnion, FiniteSet, Interval, PowerSet, ProductSet,
    Range, Set, Tuple, symbols,
)
from sympy.core.containers import TupleKind
from sympy.core.kind import NumberKind


failed = False


def check(name, compute, expected):
    global failed
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual!r}, expected {expected!r}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.splitlines())[:500]}")


def rejects_iteration(s):
    try:
        iter(s)
    except TypeError:
        return True
    return False


def element_types(s):
    return [type(e) for e in s]


x = symbols("x")
product = ProductSet(FiniteSet(x), FiniteSet(1, 2))
union = DisjointUnion(FiniteSet(x), FiniteSet(1))

# Tuple and tuple compare equal, so value checks alone miss the difference.
check("product values", lambda: list(product), [(x, 1), (x, 2)])
check("product element types", lambda: element_types(product), [Tuple, Tuple])
check("product Tuple membership", lambda: Tuple(x, 1) in product, True)
check("product scalar membership", lambda: 1 in product, False)
check("product element kind", lambda: product.kind.element_kind,
      TupleKind(NumberKind, NumberKind))
check("product subs", lambda: [e.subs(x, 3) for e in product],
      [Tuple(3, 1), Tuple(3, 2)])
check("product free_symbols", lambda: [e.free_symbols for e in product],
      [{x}, {x}])
check("product atoms", lambda: [e.atoms() for e in product], [{x, 1}, {x, 2}])

check("disjoint union values", lambda: list(union), [(x, 0), (1, 1)])
check("disjoint union element types", lambda: element_types(union), [Tuple, Tuple])
check("disjoint union Tuple membership", lambda: Tuple(x, 0) in union, True)
check("disjoint union scalar membership", lambda: 1 in union, False)
check("disjoint union subs", lambda: [e.subs(x, 3) for e in union],
      [Tuple(3, 0), Tuple(1, 1)])
check("disjoint union free_symbols", lambda: [e.free_symbols for e in union],
      [{x}, set()])
check("disjoint union atoms", lambda: [e.atoms() for e in union], [{x, 0}, {1}])

nested = ProductSet(product, FiniteSet(3))
check("nested product structure", lambda: list(nested),
      [((x, 1), 3), ((x, 2), 3)])
check("nested product outer types", lambda: element_types(nested), [Tuple, Tuple])
check("nested product inner types", lambda: [type(e[0]) for e in nested],
      [Tuple, Tuple])
check("nested product subs", lambda: [e.subs(x, 3) for e in nested],
      [Tuple(Tuple(3, 1), 3), Tuple(Tuple(3, 2), 3)])

# Vary arity, symbolic content and whether a value occurs in both summands.
check("nullary product type", lambda: element_types(ProductSet()), [Tuple])
check("unary product type", lambda: element_types(ProductSet(FiniteSet(x))),
      [Tuple])
check("numeric product types",
      lambda: element_types(ProductSet(Range(2), FiniteSet(3))), [Tuple, Tuple])
repeated = DisjointUnion(FiniteSet(x), FiniteSet(x))
check("repeated summand tags", lambda: list(repeated), [(x, 0), (x, 1)])
check("repeated summand subs", lambda: [e.subs(x, 3) for e in repeated],
      [Tuple(3, 0), Tuple(3, 1)])

check("FiniteSet of product types", lambda: element_types(FiniteSet(*product)),
      [Tuple, Tuple])
check("FiniteSet of product subs",
      lambda: {e.subs(x, 3) for e in FiniteSet(*product)},
      {Tuple(3, 1), Tuple(3, 2)})
check("FiniteSet of disjoint union types",
      lambda: element_types(FiniteSet(*union)), [Tuple, Tuple])
check("FiniteSet Basic elements", lambda: [isinstance(e, Basic) for e in FiniteSet(x)],
      [True])
check("Range Basic elements", lambda: [isinstance(e, Basic) for e in Range(2)],
      [True, True])
check("PowerSet Basic elements",
      lambda: [isinstance(e, Basic) for e in PowerSet(FiniteSet(x))], [True, True])
check("base Set is not iterable", lambda: rejects_iteration(Set()), True)
check("Interval is not iterable", lambda: rejects_iteration(Interval(0, 1)), True)

# Check the compatibility examples independently of either iterator.
pair = Tuple(1, 3)
plain = (1, 3)
check("Tuple equality", lambda: pair == plain, True)
check("Tuple hash", lambda: hash(pair), hash(plain))
check("Tuple in set of tuples", lambda: pair in {plain}, True)
check("tuple in set of Tuples", lambda: plain in {pair}, True)
check("Tuple string", lambda: str(pair), str(plain))
check("Tuple is not a builtin tuple", lambda: isinstance(pair, tuple), False)
check("Tuple slice type", lambda: type(pair[:1]), Tuple)
check("Tuple plus tuple type", lambda: type(pair + plain), Tuple)

raise SystemExit(int(failed))
