# Cause of #30661

`group_isomorphism` has a shortcut for two `FpGroup`s with the same generators and the same relators in a different order. It compares the return values of two `list.sort()` calls. `list.sort()` sorts in place and returns `None`, so the comparison is always `None == None`, and the relators are never compared. Any two `FpGroup`s whose generators compare equal are therefore declared isomorphic, whatever their relators.

## Where

`sympy/combinatorics/homomorphisms.py`, `group_isomorphism`, lines 640-648 on `3de2294ddc`:

```python
if isinstance(G, FpGroup) and isinstance(H, FpGroup):
    G = simplify_presentation(G)
    H = simplify_presentation(H)
    # Two infinite FpGroups with the same generators are isomorphic
    # when the relators are same but are ordered differently.
    if G.generators == H.generators and (G.relators).sort() == (H.relators).sort():
        if not isomorphism:
            return True
        return (True, homomorphism(G, H, G.generators, H.generators))
```

The comment states the intended condition; the second half of the `if` does not test it. The branch returns before the general code below it, which compares the orders of the two groups.

- `is_isomorphic` calls this function with `isomorphism=False`, so it returns `True` straight away. This is the reported result, and the one failing check in `repro.py`.
- `group_isomorphism` with the default `isomorphism=True` goes on to build the map sending each generator to itself. `homomorphism` checks the relators and raises `ValueError: The given images do not define a homomorphism`. The report does not mention this second symptom, but it comes from the same line.

The line dates from the commit that added the isomorphism methods (20aca41316, July 2018, PR #14861). It is already in the 1.3 source.

## How I know

All runs are on `3de2294ddc` unless stated.

1. **State at the comparison.** For the reported pair, the simplified relators are `[a**2]` and `[a**3]`. The generators compare equal, the relator lists compare unequal, and both `.sort()` calls return `None`. So `simplify_presentation` is not at fault.
2. **The general code is never reached.** With `FpGroup.order` instrumented, `is_isomorphic` on the reported pair makes 0 calls to it and returns `True`.
3. **Changing only that comparison.** I ran copies of `group_isomorphism` in which just the relator comparison was replaced: once by `False` (branch off), once by a real comparison of the sorted relators. Results of the `isomorphism=False` call:

| Pair | As is | Branch off | Relators compared |
|---|---|---|---|
| `a**2` / `a**3` (reported) | `True` | `False` | `False` |
| `a**2` / `a**4` | `True` | `False` | `False` |
| `a**3` / `a**5` | `True` | `False` | `False` |
| `a**2` / `a**3`, separate `free_group("a")` calls | `True` | `False` | `False` |
| `x**2, y**3, (x*y)**2` / `x**2, y**2, (x*y)**2` (orders 6, 4) | `True` | `False` | `False` |
| `a**2` / `c**3` (different generators) | `False` | `False` | `False` |
| `a**2` / `a**2` | `True` | `True` | `True` |
| `a**2` / no relators (infinite) | `True` | `NotImplementedError` | `NotImplementedError` |
| `x**2, y**3` / `x**2, y**5` (both infinite) | `True` | no result in 6 s | no result in 6 s |
| `x**2, y**3` / `y**3, x**2` (same group, infinite) | `True` | no result in 6 s | `True` |

   In every row with a wrong `True` for finite groups, the general code gives the right answer once it is reached. For each pair in the table that is not isomorphic but has equal generators, the call with `isomorphism=True` raises the `ValueError` above in the unmodified code.
4. **The control with generator `c` passes** because `G.generators == H.generators` is false, so the shortcut is skipped.
5. **Older versions.** SymPy 1.9, 1.12 and the tag `1.14.0` also return `True` for the reported pair.

**Why the tests miss it.** `test_isomorphisms` covers this branch with one pair, `[a**2, b**3]` against `[b**3, a**2]`, which is isomorphic. The branch says `True` for any relators, so the test cannot fail because of this bug. All its non-isomorphic pairs are permutation groups, which skip the branch.

**What the shortcut hides.** The last three rows of the table show that some infinite pairs which now get an immediate `True` would otherwise raise `NotImplementedError` or run for a long time. That is the separate limitation of the general code on infinite groups, not part of this bug.

## Not checked

- SymPy 1.3 itself: the line is in its source, but it does not import on this Python (`distutils` is missing).
- Whether the runs stopped after 6 s ever finish.
- Whether `simplify_presentation` or the general search are correct for other inputs. Only the pairs above were run.
- The SymPy test suite was not run.

## Related issues

I found no other issue that reports this bug as its own item. Considered and rejected:

- **#31296** (list of 76 defects), item W4: `is_isomorphic(G, G)` is `False` for a permutation group. By its own analysis this comes from candidate images being matched to generators in the wrong order, in the later permutation-group branch, and the answer is wrong in the opposite direction. A note in W4 reproduces #30661 on another pair (orders 6 and 4, in the table above), names the same line, and says that it is "not re-reported". So it cites this bug but does not count it among its defects.
- **#28569** (closed): `is_isomorphic` gives `False` for two copies of S3. Both are permutation groups, so this branch is skipped; only some generator mappings were being tried (PR #28570).
- **#28625** (closed): isomorphism tests between `FpGroup`s crash. The issue traces this to `GroupHomomorphism.invert`. The examples I read use different generators for the two groups, so the shortcut does not apply.
- **#28593** (closed): `invert` is wrong for homomorphisms of `FpGroup`s. It is the cause behind #28625 and does not involve this comparison.
- **#24432** (closed): `PermutationGroup.is_cyclic` is wrong for an S3. This is a mathematical error in another method.

**How I searched.** I searched the text of all SymPy issues and pull requests for `is_isomorphic` and `group_isomorphism`, for "isomorphi" together with the combinatorics module, for `FpGroup` and "finitely presented" (issue titles only read), and for comparisons of `.sort()` results. In the source, this is the only place under `sympy/` where my pattern finds a `.sort()` result being compared.

**Not searched:** the mpmath tracker, GitHub discussions, and pull requests that mention this issue, whose files are empty in the copy. In #31296 I read W4 and the titles of the other items on finitely presented groups, not every item.
