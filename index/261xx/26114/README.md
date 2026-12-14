# 26114: Sympy should add an NCPoly/FreeAlgebraElement class.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26114](https://github.com/sympy/sympy/issues/26114) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-24 |
| **Updated** | 2024-01-27 |

## Body

This issue arose from discussion on https://github.com/sympy/sympy/pull/26093, which was created to address https://github.com/sympy/sympy/issues/26041. @oscarbenjamin and I agreed that noncommutative factoring was involved enough that we should write a properly-written NCPoly class.

To kick off the discussion, here are some of @oscarbenjamin's thoughts on that PR with my responses:

> ...The interface does not need to be complete but it should have the right representation and interface on a basic level. That way people can build on it in future but the foundations will be sound.

> I am actually not sure what are common data structures or interfaces used for noncommutative polynomials. Presumably dense representations make no sense.

When implementing my not-well-grounded private _NCPoly class for the original issue, I went with a list of tuples where the first element of the tuple is the index of the generator, and the second element is the power. So if the generators are `x, y, z`, then `x**3 y x**2 z` is represented by `[(0, 3), (1, 1), (0, 2), (2, 1)]`.

Julia has an implementation which they call `FreeAssociativeAlgebra` - "free algebra" is apparently the established name for a "polynomial" ring with non-commutative generators: https://en.wikipedia.org/wiki/Free_algebra. Not sure what a good name for the class would be - `FreeAlgebraPoly`? `FAPoly`? `NCPoly`? `FAElement`? etc... An element of a free algebra is not technically a polynomial so maybe best to not have `Poly` in the name?

From https://docs.juliahub.com/AbstractAlgebra/b8V2b/0.25.2/free_associative_algebra/ it *seems* like their internal representation is just a list, with an entry for each power-one generator. So `x**3 y x**2 z` would be represented by `[0, 0, 0, 1, 0, 0, 2]` (well, not quite because they seem to use 1-indexing, but same idea). This is obviously worse than my representation if we expect there to be high powers with many consecutive instances of the same generator (i.e. `x**20 y**10`), and better if we don't.

> I imagine that this would end up looking like SymPy's existing sparse polynomials but just with a different kinds of monomials and different polynomial operations being supported. That makes me wonder to what extent the existing sparse polynomial rings could just be adapted to handle this as an alternate case:
>
> https://github.com/sympy/sympy/blob/36bcecfeb5b359238a6047c7888555e196d43c89/sympy/polys/rings.py#L227-L245

We should definitely re-use as much code as possible. One awkward part is that these "polynomials" have both left and right division. I'm not sure if it makes sense to just arbitrarily choose e.g. left division as the default division and add a special function for right division, or to make it clear via the interface that "division" on its own is not an unambiguous instruction.

(I see that `div` and `ldiv` are separate functions here but that's just so Python can handle both `self / other` and `other / self`, correct?)

> I wonder if it makes sense to allow negative powers from the outset. I would like to know how any other algebra system handles them.

As far as I can tell, `Poly` doesn't *exactly* handle negative powers. Rather, if you have e.g. `5*x**-10` it will add `x**-1` as a generator (similarly, if `5*sin(x)` is a term, then `sin(x)` will be added as a generator). If `x` and `x**-1` are both generators, the Poly class doesn't know that the two cancel out - it doesn't know that `x + x**-1 + 2` factors into `(x + 1)*(x**-1 + 1)`, for instance.

If FreeAlgebra uses Domains properly the way Poly does, I *think* we will get this level of negative power support for free.
