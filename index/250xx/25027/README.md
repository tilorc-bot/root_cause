# 25027: [plotting.plot, physics.continuum_mechanics] Add ticks to plotting function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25027](https://github.com/sympy/sympy/issues/25027) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-04 |
| **Updated** | 2023-04-20 |

## Body

### Improving the quality of the plots

It would be great if we could see a few special points like (discontinuous, non-differentiable, maximum and minimum) points being pinned in the plots. 
Something like the matplotlib function:
`matplotlib.axes.Axes.set_xticks() Function`
`matplotlib.axes.Axes.set_yticks() Function`

If this is implemented, we will be able to view the points where the shear force/bending moment is maximum in the beams.
Right now, the plots do not show them and it is difficult to make out the important points without printing them separately.

**Example:**
![Wrong_plot](https://user-images.githubusercontent.com/95158195/229739008-41b837e3-abba-48d9-9d08-82d082f2f7a8.png)

The maximum is supposed to be 12 and the minimum is supposed to be 18.




