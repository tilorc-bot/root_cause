# 29179: Paralle(StateSpace, StateSpace).doit() adds an extra empty state equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29179](https://github.com/sympy/sympy/issues/29179) |
| **State** | open |
| **Labels** | `Bug`, `physics.control` |
| **Opened** | 2026-02-16 |
| **Updated** | 2026-07-23 |

## Body

It seems that calling `.doit()` on a summation of two state space objects leaves extra state equations that are zeros. We noticed this after fixing the issues in #27651. There is an XFAIL test that shows the issue in `sympy/physics/tests/test_lti.py`:

```python
@XFAIL
def test_state_space_rewrite_from_pr_27651():
    c0, c1, c2 = symbols('c0, c1, c2', real=True)
    a0, a1, a2, a3 = symbols('a0, a1, a2, a3', real=True)
    d = symbols('d', real=True)
    s = symbols('s')
    t = TransferFunction(d, 1, s) + TransferFunction(c2*s**2 + c1*s**1 + c0,
                                                     s**4 + a3*s**3 + a2*s**2 +
                                                     a1*s**1 + a0, s)
    expected = StateSpace(
        Matrix([[0,   1,   0,   0],
                [0,   0,   1,   0],
                [0,   0,   0,   1],
                [-a0, -a1, -a2, -a3]]),
        Matrix([[0],
                [0],
                [0],
                [1]]),
        Matrix([[c0, c1, c2, 0]]),
        Matrix([[d]]))

    # The call to Parallel.doit() is not working correctly.
    assert t.rewrite(StateSpace).doit() == expected
    assert t.rewrite(StateSpace).doit() == t.doit().rewrite(StateSpace)
```
