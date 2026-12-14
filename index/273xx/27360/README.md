# 27360: Type hints for the polys module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27360](https://github.com/sympy/sympy/issues/27360) |
| **State** | open |
| **Labels** | `mypy`, `polys`, `pyright`, `typing` |
| **Opened** | 2024-12-10 |
| **Updated** | 2026-11-17 |

## Body

With many parts of the sympy codebase the difficulty with adding type annotations is that the interfaces are poorly typed e.g. returning inconsistent types in different situations. In the case of the polys module though the interfaces are actually well designed in a typing sense but there are often bugs due to the types not being checked or enforced. I think that for this part of the codebase it would make sense for all of the internal code to have type annotations which would help to pick up on bugs and I think would also make a lot of the lower-level code easier to understand. I have made a prototype of how I think the types could look for this which I will include below but first I want to explain some of the ideas.

The base of the whole domain system are things like `ZZ` which is the type that is used for integers. The actual type of elements of `ZZ` depends on whether gmpy2 or python-flint is installed and is denoted `MPZ` but gets set at runtime:
https://github.com/sympy/sympy/blob/c741214e5be1cdd0ede61bc01eecf0eb3a67ea4e/sympy/external/gmpy.py#L240-L251
There are often bugs relating to this because while these different types are compatible enough for the domain system they are not necessarily compatible elsewhere:

- Sometimes a function that should return an `int` returns an `MPZ` which in context might be a `gmpy2.mpz` or a `flint.fmpz` leading to problems elsewhere.
- Sometimes a function that should be called with an `MPZ` (or `int`) is called with the wrong type meaning that it fails somewhere.
- Sometimes in the internal polys code the types get mixed up and we end with e.g. a `DUP` polynomial that is a mixed list of `int` and e.g. `fmpz`.

There have been (and are still) bugs in both polys and ntheory related to this.

My idea for handling this for type checking is basically:
```python
if TYPE_CHECKING:

    class MPZ:
        """Either int or mpz."""
        def __add__(self, other: MPZ | int, /) -> MPZ: ...
        def __sub__(self, other: MPZ | int, /) -> MPZ: ...
        def __mul__(self, other: MPZ | int, /) -> MPZ: ...
        def __pow__(self, other: MPZ | int, /) -> MPZ: ...

else:
    try:
        from gmpy2 import mpz, mpq

        MPZ = mpz
        MPQ = mpq
        del mpz, mpq
    except ImportError:
        from fractions import Fraction

        MPZ = int
        MPQ = Fraction
        del Fraction
```
At runtime only the `else` block executes and that chooses the actual types for `MPZ` based on which modules are imported. A type checker however only sees the `if TYPE_CHECKING` block and thinks that `MPZ` is some opaque class not necessarily related to `int`, `mpz` etc. This makes it possible for the typechecker to report an error if a function claims to return an `int` but actually returns an `MPZ` and likewise for any other situation in which they get mixed up e.g.:
```python
def func(a: MPZ) -> MPZ:
    return 0 # type checker error

func(1) # type checker error
```
This way we can use a type checker to keep track of any places in the codebase where an `MPZ` should be converted to an `int` and vice-versa so we don't accidentally leak `gmpy2.mpz` in places where an `int` should be.

The `MPZ` and `MPQ` types and also python-flint's `nmod` and `fmpz_mod` types can be used as the domain elements for `ZZ`, `QQ` and `GF(p)`. In each of these cases there are different types that have some shared interface. It would be good to be able to express in the type system what that interface is so we should define it as a protocol e.g.:
```python
class RingElement(Protocol):
    """Interface for elements of an arbitrary ring."""
    def __add__(self, other: Self | int, /) -> Self: ...
    def __sub__(self, other: Self | int, /) -> Self: ...
    def __mul__(self, other: Self | int, /) -> Self: ...
    def __pow__(self, other: int, /) -> Self: ...

class FieldElement(RingElement, Protocol):
    """Interface for elements of a field."""
    def __truediv__(self, other: Self | int, /) -> Self: ...
```
This makes it possible to express in the type system the difference between the elements of a ring like `ZZ` and a field like `QQ`. We can then make the `Domain` type be a parametrised type like `Domain[T]` where `T` is the type of the elements:
```python
Ering = TypeVar("Ering", bound=RingElement)
Efield = TypeVar("Efield", bound=FieldElement)

class Domain(Generic[Ering]): ...

class IntegralDomain(Domain[Ering]): ...

class Field(IntegralDomain[Efield]): ...

class RingOfIntegers(Generic[Ering, Efield], IntegralDomain[Ering]): ...

class FieldOfFractions(Generic[Efield, Ering], Field[Efield]): ...

class IntegerRing(RingOfIntegers[MPZ, MPQ], EuclideanDomain[MPZ]):

class RationalField(FieldOfFractions[MPQ, MPZ]):

ZZ = IntegerRing()
QQ = RationalField()

class UPolyRing(Generic[Ering], Domain[UPoly[Ering]]):
```
Now the relationships between the `Domain` objects as types and the types of their elements can be understood and checked by a type checker. This makes it possible for a type checker to verify that e.g. division is only used for a field rather than a general ring. A type checker can check the following:
```python
def do_ring(a: Ering, b: Ering, D: Domain[Ering]) -> Ering:
    return a + b + D.zero

def do_field(a: Efield, b: Efield, D: Field[Efield]) -> Efield:
    return a + b / (D.zero + 1)

do_ring(ZZ(1), ZZ(2), ZZ)
do_field(QQ(1), QQ(2), QQ)
do_field(QQ(1), QQ(2), QQ)
```
The type checker can verify that all operations in `do_ring` are valid for any ring and that all operations in `do_field` are valid for any field. It can report an error if you do something like:
```python
do_ring(ZZ(1), ZZ(2), QQ) # error, elements don't match domain
do_field(ZZ(1), ZZ(2), ZZ) # error, domain is not a field

def do_ring(a: Ering, b: Ering, D: Domain[Ering]) -> Ering:
    return a + b / D.one # error, no division in general rings
```
In the lower-levels of the polys code there are lots of functions like `dup_mul`, `dmp_mul` etc that use either a list of domain elements (dup) or a list of lists of ... domain elements (dmp). These are clearly handled distinctly by different functions and so should be noted as separate types in function signatures. They are just lists though so it took a bit of thinking for how to type them and I came up with this:
```python
if TYPE_CHECKING:
    dup = list[Ering]
    dmp = list["dmp[Ering]"]

    def _dup(p: dmp[Ering]) -> dup[Ering]: ...
    def _dmp(p: dup[Ering]) -> dmp[Ering]: ...
else:

    def _dup(p: dmp[Ering]) -> dup[Ering]:
        return p

    def _dmp(p: dup[Ering]) -> dmp[Ering]:
        return p
```
This tells the type checker that `dup` and `dmp` are distinct types with `dup` being a list of ring elements and `dmp` being a (recursive) list of `dmp`. We need the functions `_dup` and `_dmp` to tell the type checker when a `dup` is converted into a `dmp` and vice-versa even though the actual implementations of these functions (in the `else` block) don't do anything. Then code like this
```python
def dup_add_ground(p, c, R):
    """Add a constant to a dense univariate polynomial in `R[x]`."""
    p = p[:]
    p[0] += c
    return p

def dmp_add_ground(p, lev, c, R):
    """Add a constant to a dense multivariate polynomial in `R[x]`."""
    p = p[:]
    if not lev:
        p[0] = dup_add_ground(p[0], c, R)
    else:
        p[0] = dmp_add_ground(p[0], lev - 1, c, R)
    return p
```
can be changed to:
```python
def dup_add_ground(p: dup[Ering], c: Ering, R: Domain[Ering]) -> dup[Ering]:
    """Add a constant to a dense univariate polynomial in `R[x]`."""
    p = p[:]
    p[0] += c
    return p

def dmp_add_ground(p: dmp[Ering], lev: int, c: Ering, R: Domain[Ering]) -> dmp[Ering]:
    """Add a constant to a dense multivariate polynomial in `R[x]`."""
    p = p[:]
    if not lev:
        p[0] = _dmp(dup_add_ground(_dup(p[0]), c, R))
    else:
        p[0] = dmp_add_ground(p[0], lev - 1, c, R)
    return p
```
Apart from type hints on the parameters and  return type the different is just the places where the `_dup` and `_dmp` functions are called so that a type checker can understand where the "conversion" happens. This now makes it possible for a type checker to distinguish the types that should be passed to e.g. `dmp_mul` vs `dup_mul` and also to know any time the domains are being mixed up like `dup_add([QQ(1)], [ZZ(2)], QQ)`.

With all of these pieces in place I expect that a fair few bugs will be fixed but also that it will be easier to keep track of what things work and don't when making changes to the polys module in future. I also think that a lot of the polys code is quite hard to understand and being able top see the types expected for the functions would help.

I have made a more complete demonstration of how various parts of the polys code would look if typed this way and it checks fine under both mypy and pyright with no `type: ignore` etc:

<details>
  <summary>Click to expand</summary>
  
  ```python
from __future__ import annotations
from typing import (
    TYPE_CHECKING,
    Protocol,
    TypeVar,
    Generic,
    overload,
    Iterable,
)

if TYPE_CHECKING:
    from typing_extensions import Self, TypeIs


if TYPE_CHECKING:

    class MPZ:
        """Either int or mpz."""

        def __new__(cls, value: MPZ | int) -> MPZ: ...

        def __int__(self) -> int: ...

        def __bool__(self) -> bool: ...

        def __pos__(self) -> MPZ: ...
        def __neg__(self) -> MPZ: ...

        def __add__(self, other: MPZ | int, /) -> MPZ: ...
        def __sub__(self, other: MPZ | int, /) -> MPZ: ...
        def __mul__(self, other: MPZ | int, /) -> MPZ: ...
        def __pow__(self, other: MPZ | int, /) -> MPZ: ...

        def __radd__(self, other: int, /) -> MPZ: ...
        def __rsub__(self, other: int, /) -> MPZ: ...
        def __rmul__(self, other: int, /) -> MPZ: ...

        def __divmod__(self, other: MPZ | int, /) -> tuple[MPZ, MPZ]: ...
        def __floordiv__(self, other: MPZ | int, /) -> MPZ: ...
        def __mod__(self, other: MPZ | int, /) -> MPZ: ...

        def __rdivmod__(self, other: int, /) -> tuple[MPZ, MPZ]: ...
        def __rfloordiv__(self, other: int, /) -> MPZ: ...
        def __rmod__(self, other: int, /) -> MPZ: ...

        def __eq__(self, other: object) -> bool: ...
        def __lt__(self, other: MPZ | int, /) -> bool: ...

    class MPQ:
        """Either Fraction or mpq."""

        @overload
        def __new__(cls, numer: MPQ | MPZ | int, denom: None = None, /) -> MPQ: ...
        @overload
        def __new__(cls, numer: MPZ | int, denom: MPZ | int, /) -> MPQ: ...

        def __new__(
            cls, numer: MPQ | MPZ | int, denom: MPZ | int | None = None, /
        ) -> MPQ: ...

        @property
        def numerator(self) -> MPZ: ...
        @property
        def denominator(self) -> MPZ: ...

        def __int__(self) -> int: ...

        def __bool__(self) -> bool: ...

        def __pos__(self) -> MPQ: ...
        def __neg__(self) -> MPQ: ...

        def __add__(self, other: MPQ | int, /) -> MPQ: ...
        def __sub__(self, other: MPQ | int, /) -> MPQ: ...
        def __mul__(self, other: MPQ | int, /) -> MPQ: ...
        def __pow__(self, other: MPQ | int, /) -> MPQ: ...

        def __radd__(self, other: int, /) -> MPQ: ...
        def __rsub__(self, other: int, /) -> MPQ: ...
        def __rmul__(self, other: int, /) -> MPQ: ...

        def __truediv__(self, other: MPQ | int, /) -> MPQ: ...
        def __rtruediv__(self, other: int, /) -> MPQ: ...

        def __eq__(self, other: object) -> bool: ...

else:
    try:
        from gmpy2 import mpz, mpq

        MPZ = mpz
        MPQ = mpq
        del mpz, mpq
    except ImportError:
        from fractions import Fraction

        MPZ = int
        MPQ = Fraction
        del Fraction


class RingElement(Protocol):
    """Interface for elements of an arbitrary ring."""

    def __eq__(self, other: object) -> bool: ...
    def __bool__(self) -> bool: ...

    def __pos__(self) -> Self: ...
    def __neg__(self) -> Self: ...

    def __add__(self, other: Self | int, /) -> Self: ...
    def __sub__(self, other: Self | int, /) -> Self: ...
    def __mul__(self, other: Self | int, /) -> Self: ...
    def __pow__(self, other: int, /) -> Self: ...

    def __radd__(self, other: int, /) -> Self: ...
    def __rsub__(self, other: int, /) -> Self: ...
    def __rmul__(self, other: int, /) -> Self: ...


class EuclideanElement(RingElement, Protocol):
    """Interface for elements of a Euclidean domain."""

    def __divmod__(self, other: Self | int, /) -> tuple[Self, Self]: ...
    def __floordiv__(self, other: Self | int, /) -> Self: ...
    def __mod__(self, other: Self | int, /) -> Self: ...

    def __rdivmod__(self, other: int, /) -> tuple[Self, Self]: ...
    def __rfloordiv__(self, other: int, /) -> Self: ...
    def __rmod__(self, other: int, /) -> Self: ...


class FieldElement(RingElement, Protocol):
    """Interface for elements of a field."""

    def __truediv__(self, other: Self | int, /) -> Self: ...
    def __rtruediv__(self, other: int, /) -> Self: ...


Ering = TypeVar("Ering", bound=RingElement)
Eeuclid = TypeVar("Eeuclid", bound=EuclideanElement)
Efield = TypeVar("Efield", bound=FieldElement)


class Domain(Generic[Ering]):
    def __call__(self, value: Ering | MPZ | int, /) -> Ering:
        raise NotImplementedError

    @property
    def zero(self) -> Ering:
        raise NotImplementedError

    @property
    def one(self) -> Ering:
        raise NotImplementedError

    def of_type(self, value: object, /) -> TypeIs[Ering]:
        raise NotImplementedError

    def __getitem__(self, value: str, /) -> UPolyRing[Ering]:
        if not isinstance(value, str):
            raise TypeError("expected string")
        return UPolyRing(self, value)

    def has_minus_sign(self, value: Ering, /) -> bool:
        return False

    def needs_brackets(self, value: Ering, /) -> bool:
        return False


class IntegralDomain(Domain[Ering]):
    def exquo(self, a: Ering, b: Ering, /) -> Ering:
        raise NotImplementedError


class EuclideanDomain(IntegralDomain[Eeuclid]):
    def div(self, a: Eeuclid, b: Eeuclid, /) -> tuple[Eeuclid, Eeuclid]:
        raise NotImplementedError

    def rem(self, a: Eeuclid, b: Eeuclid, /) -> Eeuclid:
        raise NotImplementedError

    def quo(self, a: Eeuclid, b: Eeuclid, /) -> Eeuclid:
        raise NotImplementedError


class Field(IntegralDomain[Efield]):
    pass


class RingOfIntegers(Generic[Ering, Efield], IntegralDomain[Ering]):
    def get_field(self) -> Field[Efield]:
        raise NotImplementedError


class FieldOfFractions(Generic[Efield, Ering], Field[Efield]):
    def get_ring(self) -> IntegralDomain[Ering]:
        raise NotImplementedError

    def numer(self, value: Efield, /) -> Ering:
        raise NotImplementedError

    def denom(self, value: Efield, /) -> Ering:
        raise NotImplementedError


class InexactDivision(Exception): ...


class DomainError(Exception): ...


class IntegerRing(RingOfIntegers[MPZ, MPQ], EuclideanDomain[MPZ]):
    """Ring of integers, `ZZ`."""
    def __repr__(self) -> str:
        return "ZZ"

    def __call__(self, value: MPZ | int, /) -> MPZ:
        return MPZ(value)

    @property
    def zero(self) -> MPZ:
        return MPZ(0)

    @property
    def one(self) -> MPZ:
        return MPZ(1)

    def of_type(self, value: object, /) -> TypeIs[MPZ]:
        return isinstance(value, MPZ)

    def get_field(self) -> RationalField:
        return QQ

    def exquo(self, a: MPZ, b: MPZ, /) -> MPZ:
        q, r = divmod(a, b)
        if r:
            raise InexactDivision
        return q

    def div(self, a: MPZ, b: MPZ, /) -> tuple[MPZ, MPZ]:
        return divmod(a, b)

    def rem(self, a: MPZ, b: MPZ, /) -> MPZ:
        return a % b

    def quo(self, a: MPZ, b: MPZ, /) -> MPZ:
        return a // b

    def has_minus_sign(self, value: MPZ, /) -> bool:
        return value < 0


class RationalField(FieldOfFractions[MPQ, MPZ]):
    """Field of rational numbers, `QQ`."""
    def __call__(
        self, numer: MPQ | MPZ | int, denom: MPZ | int | None = None, /
    ) -> MPQ:
        if denom is None:
            return MPQ(numer)
        elif isinstance(numer, (MPZ, int)):
            return MPQ(numer, denom)
        else:
            raise TypeError("expected integer or fraction")

    @property
    def zero(self) -> MPQ:
        return MPQ(0)

    @property
    def one(self) -> MPQ:
        return MPQ(1)

    def get_ring(self) -> IntegerRing:
        return ZZ

    def numer(self, value: MPQ, /) -> MPZ:
        return value.numerator

    def denom(self, value: MPQ, /) -> MPZ:
        return value.numerator

    def exquo(self, a: MPQ, b: MPQ, /) -> MPQ:
        return a / b


ZZ = IntegerRing()
QQ = RationalField()

e = QQ.get_ring()(1) + 2
f = ZZ.get_field()(1) + 2
g = QQ.numer(QQ(1, 2))


def do_ring(a: Ering, b: Ering, D: Domain[Ering]) -> Ering:
    return a + b + D.zero


def do_field(a: Efield, b: Efield, D: Field[Efield]) -> Efield:
    return a + b / (D.zero + 1)


do_ring(ZZ(1), ZZ(2), ZZ)
do_field(QQ(1), QQ(2), QQ)
do_field(QQ(1), QQ(2), QQ)


if TYPE_CHECKING:
    dup = list[Ering]
    dmp = list["dmp[Ering]"]

    def _dup(p: dmp[Ering]) -> dup[Ering]: ...
    def _dmp(p: dup[Ering]) -> dmp[Ering]: ...
else:

    def _dup(p: dmp[Ering] | list[Ering]) -> dup[Ering]:
        return p

    def _dmp(p: dup[Ering] | list[dmp[Ering]]) -> dmp[Ering]:
        return p


def dup_add_coeffs(p: dup[Ering], R: Domain[Ering]) -> Ering:
    return sum(p, R.zero)


def dmp_add_coeffs(p: dmp[Ering], lev: int, R: Domain[Ering]) -> Ering:
    if not lev:
        return dup_add_coeffs(_dup(p), R)
    else:
        return dup_add_coeffs([dmp_add_coeffs(pi, lev - 1, R) for pi in p], R)


def dup_rem(p: dup[Eeuclid], m: Eeuclid, R: EuclideanDomain[Eeuclid]) -> dup[Eeuclid]:
    return [a % m for a in p]


a = [MPZ(1)]
b = [_dmp([MPZ(2), MPZ(3)]), _dmp(a)]

assert dmp_add_coeffs(b, 1, ZZ) == MPZ(6)
assert dup_add_coeffs(_dup(b[0]), ZZ)
assert dup_rem(a, MPZ(2), ZZ) == a


class UPoly(Generic[Ering]):
    """Dense univariate polynomial elements."""
    _ring: UPolyRing[Ering]
    _coeffs: list[Ering]

    def __new__(
        cls, coeffs: Iterable[Ering], ring: UPolyRing[Ering], /
    ) -> UPoly[Ering]:
        return cls._new(dup_strip(coeffs, ring.dom), ring)

    @classmethod
    def _new(cls, coeffs: list[Ering], ring: UPolyRing[Ering], /) -> UPoly[Ering]:
        obj = object.__new__(cls)
        obj._coeffs = coeffs
        obj._ring = ring
        return obj

    def __repr__(self) -> str:
        return dup_pretty(self._coeffs, self._ring.gen_name, self._ring.dom)

    def degree(self) -> int:
        return dup_degree(self._coeffs)

    def coeffs(self) -> tuple[Ering, ...]:
        return tuple(self._coeffs)

    def __bool__(self) -> bool:
        return bool(self._coeffs)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, UPoly) and self._ring == other._ring:
            return self._coeffs == other._coeffs
        else:
            return NotImplemented

    def __pos__(self) -> UPoly[Ering]:
        return self

    def __neg__(self) -> UPoly[Ering]:
        coeffs = dup_neg(self._coeffs, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def __add__(self, other: UPoly[Ering] | Ering | MPZ | int, /) -> UPoly[Ering]:
        if isinstance(other, UPoly) and self._ring == other._ring:
            return self._add(other)
        elif self._ring.dom.of_type(other):
            return self._add_ground(other)
        elif isinstance(other, (int, MPZ)):
            return self._add_ground(self._ring.dom(other))
        else:
            return NotImplemented

    def __radd__(self, other: Ering | MPZ | int, /) -> UPoly[Ering]:
        if self._ring.dom.of_type(other):
            return self._add_ground(other)
        elif isinstance(other, (int, MPZ)):
            return self._add_ground(self._ring.dom(other))
        else:
            return NotImplemented

    def __sub__(self, other: UPoly[Ering] | Ering | MPZ | int, /) -> UPoly[Ering]:
        if isinstance(other, UPoly) and self._ring == other._ring:
            return self._sub(other)
        elif self._ring.dom.of_type(other):
            return self._sub_ground(other)
        elif isinstance(other, (int, MPZ)):
            return self._sub_ground(self._ring.dom(other))
        else:
            return NotImplemented

    def __rsub__(self, other: Ering | MPZ | int, /) -> UPoly[Ering]:
        if self._ring.dom.of_type(other):
            return self._sub_ground(other)
        elif isinstance(other, (int, MPZ)):
            return self._sub_ground(self._ring.dom(other))
        else:
            return NotImplemented

    def __mul__(self, other: UPoly[Ering] | Ering | MPZ | int, /) -> UPoly[Ering]:
        if isinstance(other, UPoly) and self._ring == other._ring:
            return self._mul(other)
        elif self._ring.dom.of_type(other):
            return self._mul_ground(other)
        elif isinstance(other, (int, MPZ)):
            return self._mul_ground(self._ring.dom(other))
        else:
            return NotImplemented

    def __rmul__(self, other: Ering | MPZ | int, /) -> UPoly[Ering]:
        if self._ring.dom.of_type(other):
            return self._mul_ground(other)
        elif isinstance(other, (int, MPZ)):
            return self._mul_ground(self._ring.dom(other))
        else:
            return NotImplemented

    def __pow__(self, other: int, /) -> UPoly[Ering]:
        if isinstance(other, int):
            return self._pow(other)
        else:
            return NotImplemented

    def _add_ground(self, ground: Ering, /) -> UPoly[Ering]:
        coeffs = dup_add_ground(self._coeffs, ground, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def _sub_ground(self, ground: Ering, /) -> UPoly[Ering]:
        coeffs = dup_sub_ground(self._coeffs, ground, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def _mul_ground(self, ground: Ering, /) -> UPoly[Ering]:
        coeffs = dup_mul_ground(self._coeffs, ground, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def _add(self, other: UPoly[Ering], /) -> UPoly[Ering]:
        coeffs = dup_add(self._coeffs, other._coeffs, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def _sub(self, other: UPoly[Ering], /) -> UPoly[Ering]:
        coeffs = dup_sub(self._coeffs, other._coeffs, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def _mul(self, other: UPoly[Ering], /) -> UPoly[Ering]:
        coeffs = dup_mul(self._coeffs, other._coeffs, self._ring.dom)
        return UPoly(coeffs, self._ring)

    def _pow(self, other: int, /) -> UPoly[Ering]:
        coeffs = dup_pow(self._coeffs, other, self._ring.dom)
        return UPoly(coeffs, self._ring)


def dup_zero(R: Domain[Ering]) -> dup[Ering]:
    """Return the zero polynomial in `R[x]`."""
    return []


def dup_one(R: Domain[Ering]) -> dup[Ering]:
    """Return the one polynomial in `R[x]`."""
    return [R.one]


def dup_gen(R: Domain[Ering]) -> dup[Ering]:
    """Return the generator polynomial in `R[x]`."""
    return [R.zero, R.one]


def dup_degree(p: dup[Ering]) -> int:
    """Degree of dense univariate polynomial in `R[x]`. (-1 for the zero poly)."""
    return len(p) - 1


def dup_strip(p: dup[Ering] | Iterable[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Remove leading zeros from a dense univariate polynomial in `R[x]`."""
    return _dup_strip(list(p), R)


def _dup_strip(p: dup[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Remove leading zeros from a dense univariate polynomial in `R[x]`.

    Mutates `p` in place so must be called with a copy of `p`.
    """
    while p and not p[-1]:
        p.pop()
    return p


def dup_shift(p: dup[Ering], n: int, R: Domain[Ering]) -> dup[Ering]:
    """Multiply `p` in `R[x]` by `x**n`."""
    return [R.zero] * n + p


def dup_neg(p: dup[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Negate a dense univariate polynomial in `R[x]`."""
    return [-a for a in p]


def dup_add_ground(p: dup[Ering], c: Ering, R: Domain[Ering]) -> dup[Ering]:
    """Add a constant to a dense univariate polynomial in `R[x]`."""
    p = p[:]
    p[0] += c
    return p


def dmp_add_ground(p: dmp[Ering], lev: int, c: Ering, R: Domain[Ering]) -> dmp[Ering]:
    """Add a constant to a dense multivariate polynomial in `R[x]`."""
    p = p[:]
    if not lev:
        p[0] = _dmp(dup_add_ground(_dup(p[0]), c, R))
    else:
        p[0] = dmp_add_ground(p[0], lev - 1, c, R)
    return p


def dup_sub_ground(p: dup[Ering], c: Ering, R: Domain[Ering]) -> dup[Ering]:
    """Subtract a constant from a dense univariate polynomial in `R[x]`."""
    p = p[:]
    p[0] -= c
    return p


def dup_mul_ground(p: dup[Ering], c: Ering, R: Domain[Ering]) -> dup[Ering]:
    """Multiply a dense univariate polynomial in `R[x]` by a constant."""
    if not c:
        return []
    else:
        return _dup_strip([a * c for a in p], R)


def dup_add(p: dup[Ering], q: dup[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Add dense univariate polynomials in `R[x]`."""
    n, m = len(p), len(q)
    if n < m:
        p, q = q, p
        n, m = m, n
    return _dup_strip([a + b for a, b in zip(p, q)] + p[m:], R)


def dup_sub(p: dup[Ering], q: dup[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Subtract dense univariate polynomials in `R[x]`."""
    n, m = len(p), len(q)
    if n < m:
        p, q = q, p
        n, m = m, n
    return _dup_strip([a - b for a, b in zip(p, q)] + p[m:], R)


def dup_mul(p: dup[Ering], q: dup[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Multiply dense univariate polynomials in `R[x]`."""
    if not p or not q:
        return dup_zero(R)
    else:
        return _dup_mul_long(p, q, R)


def _dup_mul_long(p: dup[Ering], q: dup[Ering], R: Domain[Ering]) -> dup[Ering]:
    """Multiply dense univariate polynomials in `R[x]`."""
    r = dup_zero(R)
    for i, qi in enumerate(q):
        r = dup_add(r, dup_shift(dup_mul_ground(p, qi, R), i, R), R)
    return r


def dup_pow(p: dup[Ering], n: int, R: Domain[Ering]) -> dup[Ering]:
    """Raise a dense univariate polynomial in `R[x]` to the power `n`."""
    if n < 0:
        raise DomainError("exponent must be non-negative")
    elif not n:
        return dup_one(R)
    elif n == 1:
        return p
    else:
        return _dup_pow(p, n, R)


def _dup_pow(p: dup[Ering], n: int, R: Domain[Ering]) -> dup[Ering]:
    """Raise a dense univariate polynomial in `R[x]` to the power `n`."""
    result = dup_one(R)
    base = p

    while n:
        if n & 1:
            result = dup_mul(result, base, R)
        n >>= 1
        base = dup_mul(base, base, R)

    return result

def dup_pretty(p: dup[Ering], gen: str, dom: Domain[Ering]) -> str:
    """Pretty-print a dense univariate polynomial in `R[x]`.

    >>> print(dup_pretty([1, 2, 3], "x", ZZ))
    3*x^2 + 2*x + 1

    """
    d = dup_degree(p)

    if d == -1:
        return "0"
    elif d == 0:
        return f"{p[0]}"

    terms = list(enumerate(p))[::-1]
    first = len(terms) - 1
    parts = []
    for i, c in terms:
        if not c:
            continue
        if c == dom.one:
            if i == 0:
                part = "+ 1"
            elif i != first:
                part = "+ "
            else:
                part = ""
        elif c == -dom.one:
            if i == 0:
                part = "- 1"
            else:
                part = "-"
        else:
            if dom.has_minus_sign(c):
                c = -c
                part = "- "
            elif i != first:
                part = "+ "
            else:
                part = ""
            if dom.needs_brackets(c):
                part += f"({c})"
            else:
                part += f"{c}"
            if i != 0:
                part += '*'
        if i == 0:
            pass
        elif i == 1:
            part += f'{gen}'
        else:
            part += f"{gen}^{i}"
        parts.append(part)

    return " ".join(parts)


class UPolyRing(Generic[Ering], Domain[UPoly[Ering]]):
    """Ring of univariate polynomials over a domain.

    >>> R = UPolyRing(ZZ, "x")
    >>> R
    ZZ['x']
    >>> R([1, 2])
    2*x + 1
    >>> x = R.gen
    >>> x
    x
    >>> (x**2 + 1)**2
    x^4 + 2*x^2 + 1
    """
    dom: Domain[Ering]
    gen_name: str

    def __new__(cls, dom: Domain[Ering], gen: str, /) -> UPolyRing[Ering]:
        obj = object.__new__(cls)
        obj.dom = dom
        obj.gen_name = gen
        return obj

    def __repr__(self) -> str:
        return f"{self.dom}[{self.gen_name!r}]"

    def __call__(
        self, coeffs: Iterable[Ering | MPZ | int] | UPoly[Ering] | Ering | MPZ | int, /
    ) -> UPoly[Ering]:
        if isinstance(coeffs, (MPZ, int)):
            coeffs_e = [self.dom(coeffs)]
        elif self.dom.of_type(coeffs):
            coeffs_e = [coeffs]
        elif isinstance(coeffs, UPoly):
            if coeffs._ring == self:
                return coeffs
            else:
                raise DomainError
        else:
            coeffs_e = [self.dom(c) for c in coeffs]
        return self.from_coeffs(coeffs_e)

    def from_coeffs(self, coeffs: Iterable[Ering], /) -> UPoly[Ering]:
        return UPoly(coeffs, self)

    @property
    def zero(self) -> UPoly[Ering]:
        return self.from_coeffs(dup_zero(self.dom))

    @property
    def one(self) -> UPoly[Ering]:
        return self.from_coeffs(dup_one(self.dom))

    @property
    def gen(self) -> UPoly[Ering]:
        dom = self.dom
        return self.from_coeffs(dup_gen(dom))

    def of_type(self, value: object, /) -> TypeIs[UPoly[Ering]]:
        return isinstance(value, UPoly) and value._ring == self

    def needs_brackets(self, value: UPoly[Ering], /) -> bool:
        return value.degree() > 0


R = UPolyRing(ZZ, "x")
p = R([1, 1])
R2 = UPolyRing(R, "y")
p2 = R2([p, 1])
print(f"({p2})^2 = {p2 ** 2}")

import doctest
doctest.testmod()
  ```
</details>
