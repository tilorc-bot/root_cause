# 17800: It needs to be possible to create an empty Plot object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17800](https://github.com/sympy/sympy/issues/17800) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2019-10-25 |
| **Updated** | 2019-10-26 |

## Body

Some background:

In PyPlot, it's fairly trivial to create an empty axes using `subplots()` and then iterate over several data trials, plotting each one in an _automatically_ different color on the same axes. Usually metadata of the trial is used to create a label for legend entries, but I digress.

Issue:

In SymPy's plotting tool, `plot(*)` will not place the plot on an existing axes. One has to use `extend(plot(*))`. But here's the kicker: there's no way to create a blank or empty Plot object. The documentation implies these objects are effectively containers; they're even indexable in that fashion. A common necessity for any sort of container is being able to create an empty one during initialization.

I'm going to pre-empt the potential argument of "Why don't you just plot your first data set and then extend each time afterwords, checking to make sure you're not in the first iteration?" While that may be a solution to this particular scenario, it's inelegant and somewhat flies in the face of how containers are supposed to work.


I'm not sure how difficult a change like this would be. I'd be willing to give a crack at it or work with somebody on it.
