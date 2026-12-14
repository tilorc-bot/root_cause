# 20894: Better stringpict abstraction in the pretty printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20894](https://github.com/sympy/sympy/issues/20894) |
| **State** | open |
| **Labels** | `printing.pretty` |
| **Opened** | 2021-02-01 |
| **Updated** | 2021-02-01 |

## Body

When working on https://github.com/sympy/sympy/pull/20868, I realized that the stringPict abstraction is limited in some ways. stringPict basically represents a rectangular set string of characters, along with a "baseline". There are methods to place these rectangles alongside each other. The baseline determines how rectangles of different height are placed left or right of each other. It allows aligning things like fractions along the fraction, which may not be in center of the rectangle, e.g.

```
      1
1 + ──────
     2
    x  + 1
```

This is a pretty reasonable abstraction and it works pretty well to pretty print most expressions. The problem with it is that when you combine two stringPicts, you get a new stringPict, which has no idea that it was combined with two existing stringPicts. That makes it difficult to do more advanced calculations. For example, in https://github.com/sympy/sympy/pull/20868, we want to have `{...|...}` where the `{`, `|`, and `}` are all the same height, which is based on the maximum height of the thing of the left and right.

```
⎧  1   │             ⎫
⎨───── │ x ∊ ℕ, y ∊ ℕ⎬
⎩x + y │             ⎭
```

This is achieved by creating a temporary object with the left and right to abstract its maximum height, then using that height for the full object https://github.com/sympy/sympy/pull/20868/files#diff-ee02f5df1cfcbac4a70392a2d6fd526f8f46f5433e6a2f1d428589e1b120b6f5R1333.

Another issue, which is not fixed in that pull request, is that the baseline for the left and right parts of the set should be independent (the baseline for the full set object should be the center, so that it aligns with the `}`).  Right now, the baseline is assumed to be uniform, because that's how `stringPict.next` works. This leads to things like

```
⎧  │ ⎛1     ⎞⎫
⎪x │ ⎜── > 0⎟⎪
⎨  │ ⎜ 2    ⎟⎬
⎪  │ ⎝x     ⎠⎪
⎩  │         ⎭
```

Here the `x` is centered with the `(1/x**2 > 0)`, where it really should be centered independently. 

It's probably possible to fix this issue with the current design, but it would be simpler to manipulate stringPict objects if there were a representation that kept track of how a stringpict was built from intermediate stringPicts. stringPict would then have its own expression tree (it may or may not make sense to use Basic for this), which represents the vertically or horizontally stacked pictures. 

This would also enable interesting things. For example, we could also annotate each sub-rectangle with the corresponding sub-expression of the actual expression that printed it. It wouldn't be much work beyond that to build a simple console based equation editor. Such a thing would be cool, although I admit that for most people nowadays, a browser based equation editor would be more useful in practice. 

But I think it could also enable things like smarter line wrapping for large equations (you could force the line breaks to occur at subrectangular stack points, or even at points corresponding to specific parts of the expression like at an operator, instead of just at the terminal width).
