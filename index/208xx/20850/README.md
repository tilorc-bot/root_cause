# 20850: piecewise_fold does not terminate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20850](https://github.com/sympy/sympy/issues/20850) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2021-01-22 |
| **Updated** | 2021-11-15 |

## Body

I'm having an issue with piecewise_fold on sympy 1.7: it doesn't finish.
The equation I'm trying to fold is rather long but of the form
` Piecewise((100000.0 - 100500.0*_calcium_dynamics__APtrack, piecewise_fold(p1)), (-500.0*_calcium_dynamics__APtrack, True))`
where p1 is of the form `ITE(Abs(_membrane__V) < 1.3356169352749131e-6, 1.0*.... < -150000.0, ITE(Abs(_membrane__V) < 2.6712338705498263e-6, 1.0*...< -150000.0, 1.0*<1500))`

