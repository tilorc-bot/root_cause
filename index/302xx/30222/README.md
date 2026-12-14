# 30222: Make `satask` handle more cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30222](https://github.com/sympy/sympy/issues/30222) |
| **State** | open |
| **Labels** | `assumptions`, `assumptions.satask`, `assumptions.sathandlers` |
| **Opened** | 2026-08-06 |
| **Updated** | 2026-08-06 |

## Body

Currently `satask` gives None for a large number of cases that the old assumptions or recursive handlers correctly give True/False for. To completely replace the old assumptions and the non-sat based functions in the new assumption system, we need to implement sathandlers for all of the cases that `satask` doesn't handle yet. 

`satask` has serious performance and correctness issues that can not be ignored while working on this task. However, as those issues are large and complicated, it makes sense to work on implementing new handlers as a way to understand those issues better. It should be much more approachable to implement small additions to `satask` and document any issues that arise with respect to performance and correctness as those are worked on. 

I wouldn't worry too much about the performance and correctness issues with the sathandlers/satask when starting to work on this issue. It would probably be better to come back and read the following sections once you've opened a draft PR to add new sathandler rules. 

### Performance Issues

I won't explain most of the performance issues here as they are already discussed in other issues/places such as 
- https://github.com/sympy/sympy/issues/30121
- https://github.com/sympy/sympy/issues/27477
- https://github.com/sympy/sympy/issues/25485
- https://tilorc.github.io/posts/speeding-up-the-new-assumptions/

(Granted, a lot more can be written about it and some of those issues are a bit outdated.)

Something I haven't talked about in any of those places is how important the way you write a handler can be.

There are many equivalent ways of adding the same rule as a handler and they can have vastly different performance implications. Ultimately, sathandlers will be converted to [CNF](https://en.wikipedia.org/wiki/Conjunctive_normal_form) formula and the number and size of clauses can matter a lot. There are several factors worth thinking about:
- Some formula might be more difficult to convert to CNF and some will end up much bigger and more complicated once in CNF. [The conversion algorithm can also be improved.](https://github.com/sympy/sympy/issues/7174)
- Once in CNF, there are several factors to consider. Bigger formula will take more memory and increase costs that depend linearly on the size of the formula and some that can increase much faster than linearly. In particular, we should keep on eye on:
   + number of clauses
   + size of clauses (many small clauses should be better than a few big ones)
   + number of distinct variables in the formula

While working on new handlers, we should profile the conversion to CNF and keep statistics about the properties of the output formula


### Correctness Issues

It's quite easy to write handlers that incorrect in very subtle ways and it can be quite hard to debug those issues. For example, I'm still not quite sure what is causing this issue
- https://github.com/sympy/sympy/issues/27662

despite I (and KeyronLinerez) [spending a large amount of time on it](https://github.com/sympy/sympy/pull/27698). That was over a year ago, so with the help of current frontier llms, it might be a lot easier to fix. But even with the help of llms, us humans should still understand the fixes and understanding the reason an llm's fix works could take a lot of time if the reasons for the fix are inherently complex. 

It might be worth using something like lean to formally verify the correctness of sathandlers. If we were to do that, we could probably have llms write the sathandlers and proofs for their correctness. Alternatively, just adding tools to help with debugging and understanding things would help a lot and would be a lot easier. A unit test that generates weird queries to try to get `satask` to raise the contradictary assumption exception when the assumptions are not contradictory could also be useful for catching bugs with how the sathandlers are defined. 
