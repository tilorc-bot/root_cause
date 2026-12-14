# 26161: Feedback should act like a TransferFunction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26161](https://github.com/sympy/sympy/issues/26161) |
| **State** | open |
| **Labels** | `physics.control` |
| **Opened** | 2024-02-02 |
| **Updated** | 2024-03-01 |

## Body

I have this control system where I do successive feedback loop closure:

```python
import sympy as sm
import sympy.physics.control as cn

Ib, Is, c, m, h, g, l2, l1 = sm.symbols('I_b, I_s, c, m, h, g, l2, l1',
                                        real=True, nonnegative=True)
KD, KP, v = sm.symbols('K_D, K_P, v', real=True)
s = sm.symbols('s')

tau1_sq = (Ib + m*h**2)/m/g/h
tau2 = l2/v
tau3 = v/(l1 + l2)
K = v**2/g/(l1 + l2)

Gtheta = cn.TransferFunction(-K*(tau2*s + 1), tau1_sq*s**2 - 1, s)
Gdelta = cn.TransferFunction(1, Is*s**2 + c*s, s)
Gpsi = cn.TransferFunction(1, tau3*s, s)
Dcont = cn.TransferFunction(KD*s, 1, s)
PIcont = cn.TransferFunction(KP, s, s)
Gunity = cn.TransferFunction(1, 1, s)

Ginner = cn.Feedback(Dcont*Gdelta, Gtheta)

Gouter = cn.Feedback(PIcont*Ginner*Gpsi, Gunity)
```

This returns:

```
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[1], line 23
     19 Gunity = cn.TransferFunction(1, 1, s)
     21 Ginner = cn.Feedback(Dcont*Gdelta, Gtheta)
---> 23 Gouter = cn.Feedback(PIcont*Ginner*Gpsi, Gunity)

File ~/miniconda/lib/python3.9/site-packages/sympy/physics/control/lti.py:718, in TransferFunction.__mul__(self, other)
    716     return Series(self, *arg_list)
    717 else:
--> 718     raise ValueError("TransferFunction cannot be multiplied with {}."
    719         .format(type(other)))

ValueError: TransferFunction cannot be multiplied with <class 'sympy.physics.control.lti.Feedback'>.
```

We should be able to use `Feedback` objects in this way, as it simply represents a transfer function. You are required to call `Ginner.doit()` to convert the `Feedback` object to a `TransferFunction` to move forward in the successive loop closure.

I'd also expect things like `Feedback.num` and `Feedback.den` to work. So can `Feedback` be a subclass of a `TransferFunction`?

