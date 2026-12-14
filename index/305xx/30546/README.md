# 30546: FLINT-Backed Multivariate Polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30546](https://github.com/sympy/sympy/issues/30546) |
| **State** | open |
| **Labels** | `flint`, `polys` |
| **Opened** | 2026-09-20 |
| **Updated** | 2026-10-11 |

## Body

I've been wanting to restart [this](https://drive.google.com/file/d/1KCJmx-uxM1QvxGpM9gCsw7RvQyW2MPQg/view?usp=sharing) project, but since it has been cold for a long time now, the plan needs updating.

Our original proposal was separating the interfacing and implementational logic in `PolyRing` and `PolyElement`, turning them both into superclasses that purely handle the interfacing logic, and creating pure-Python and FLINT-backed subclasses that override the implementational logic. The pure-Python subclasses (`PyPolyRing` and `PyPolyElement`) would absorb the existing implementation, with the FLINT-backed subclasses (`FPolyRing` and `FPolyElement`) using python-flint's `mpoly` wherever python-flint exposes an equivalent, and bootstrapping to the pure-Python implementation wherever it doesn't, or wherever SymPy and python-flint disagree.

Although, I noticed that a GSoC'26 project has done lots of work here. #30049 and its follow-ups (#30237, #30242) already did the "absorbing" part, in a different place though. The implementations now live as raw `dict` functions in `sparsetools.py` / `sparseprs.py`, and `PolyElement`'s `_`-methods wrap around them. So the base classes essentially are the Python backend already, and only the FLINT subclasses still need to exist. I think this changes several things, and I'd rather settle the queries popping up in my mind beforehand than rediscover them during review. I have my own views on each, and I've tried to roughly order them by urgency.

### 1. When should a `_`-method exist?

Review of #28310 led to an understanding that there are supposed to be underscored internal methods that subclasses override. Although while skimming the review comments of #30049, I came across [this comment](https://github.com/sympy/sympy/pull/30049#discussion_r3579154396) saying pairs like `square` / `_square` probably don't make sense any more now that `smp_square` does the work. `_square` was removed there, so `square` now has no private helper in `rings.py`, while `quo_ground` / `_quo_ground` for example have survived. These pull in opposite directions, unless the rule is what I think it should be:

> A `_`-method exists iff either the public method has coercion, a union type, or validation to strip off (basically some interfacing logic), or the FLINT subclass will override the implementation while the public dispatch stays shared. Otherwise the public method calls `smp_*` directly.

For instance, `square` has a strict signature in `rings.py`, so there's no dispatch to do, and the FLINT subclass can override `square` itself with no `_square` needed. `quo` on the other hand has overloads and needs zero/ring checks, and in the FLINT subclass the implementation is just `a // b`, the same way `DUP_Flint._quo` is one floor division. So `quo` should validate and dispatch to a `_quo`, instead of today's `return self.div(G)[0]` which computes and discards a remainder that the flint path would never need. Similarly for `exquo` (flint `a / b`) and `rem`, and for the internal methods that currently route back through public dispatchers, like `_mod` goes through `rem`, `_floordiv` through `quo`, and `_truediv` through `exquo` (with `_truediv` also carrying three overloads on an internal method, which rather defeats the point of having a tighter signature).

Does this rule sound right? If yes, then in my opinion the first step back into this project is strictifying the division family, with no behaviour change for valid inputs.

### 2. gh-28395

The issue described there persists still. Over `ZZ[x]`, `x / 2 == 0` (Euclidean, via `_floordiv_ground`) while `x / (2*R.one)` raises `ExactQuotientFailed` (exact, via `_truediv`, which itself routes through `exquo`). I'd implement exactly what the OP suggests, that is, add `exquo_ground` and use it in `__truediv__` / `__rtruediv__` so both cases are exact division. The dense side already went this way in #28399 (`dup_exquo_ground`). This was split out of #28310 originally because it changes behaviour, so it should be its own PR, after the strictification one.

Is that still the preference?

### 3. Where should the FLINT/SymPy boundary be placed, and how?

I have two plausible designs in mind.

The first is a `dict` preferring class boundary, where `FPolyRing` / `FPolyElement` are chosen at ring construction. `FPolyElement` stays a `dict` and overrides only the heavy `_`-methods, which convert to flint, do their thing, and convert the result back. The un-overridden methods run the inherited Python code on the same object with no conversion at all, which I think is a better fallback than how `DUP_Flint` bootstraps through a `to_DMP_Python()` round trip. This can land incrementally, and it shouldn't break anything that reads or mutates elements through the `dict` protocol, so `ring_series.py` should keep working untouched (that's what I think as far as I've thought about it).

The second is an `mpoly` preferring boundary, where `_rep` holds a flint poly and the element is not a `dict`. Performance should be better here and it's closest to how `DUP_Flint` works, but it breaks the `dict` protocol that `ring_series` depends on, so it sits behind a `ring_series` refactor and can't land incrementally the way the first design can.

The thing is that `DMP` stores its data in the `_rep` attribute, so swapping the representation is straightforward in the dense poly case, as `DUP_Flint` shows. On the other hand, `PolyElement` is its own data since it subclasses `dict`, so we can't do that trick on the sparse side.

So, which design should we go with? Is the first one the right step? And if a raw `dict` refactor of `ring_series` is affordable, or already on some roadmap that I am unaware of(roughly how #30049 refactored `rings.py`), would that open up the second design later? I'd go with the first, but the second looks tempting because of the higher performance ceiling.

### 4. How will the backend be selected?

This one seems comparatively straightforward. `PolyRing.__new__` selects `FPolyRing` under the same conditions where `DMP.new` chooses `DUP_Flint` (gated through `GROUND_TYPES`, which `SYMPY_GROUND_TYPES=auto` resolves when python-flint is installed), plus a supported coefficient domain (`ZZ` / `QQ`, and eventually `GF(p)`), plus a monomial ordering that maps onto one flint supports (`lex`, `grlex`, `grevlex` to `lex`, `deglex`, `degrevlex` respectively).

Is that alright?

### 5. How to work alongside #30380 and #30244

These have been idle for about a month now. I don't know the exact specifications of that GSoC project, but I can see they move some gcd code out of `rings.py`. How should this project be paced around them? Should I avoid touching the `_gcd*` and `sparsegcd` code entirely and sequence the flint gcd override after they're merged? 

_CC @luca-berton1_

---

if the rule for the existence of `_`-methods is alright, then roughly this is how the project will probably look like:

- strictify the division family (i.e. add `_quo` / `_quo_list` / `_exquo` / `_exquo_list` and a single divisor `_rem`, make `quo` / `exquo` / `rem` validate and dispatch into them, and stop the internal methods routing back through the public ones.)  
- validation pass over the remaining public methods  
- close gh-28395 
- `mpoly` protocol stubs in `external/gmpy.py` 
- `DMP_Flint` 
- `FPolyRing` / `FPolyElement` (boilerplatey code) 
- per op overrides. 

And then we can finally run some benchmarks. 

This obviously gets divided into multiple PRs and ordering between dense and sparse can change too.

---

_CC: @oscarbenjamin_
