# 8954: integrate (1/ ( (A + (B-A)/L*x)^4 - C^4  ) ) 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8954](https://github.com/sympy/sympy/issues/8954) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-02-06 |
| **Updated** | 2018-05-23 |

## Body

Hi,
I would like to calculate the indefinite integral of this function 1/ ( (A + (B-A)/L*x)^4 - C^4  )  so I typed in python3 shell:

A, B, C, L, T, G, theta, x = sp.symbols('A B C L T G theta x', positive=True, finite=True)

integrale = sp.integrate( sp.Pow( sp.Pow(A + (B-A)*x/L, 4) - sp.Pow(C,4), -1), x )

But it gives me this output:

```
L**4*(I*log(x + (-I*A*C*L/Abs(A - B) - A*L + I*B*C*L/Abs(A - B))/(A - B))/(4*C**3*L**3*Abs(A - B)) - I*log(x + (I*A*C*L/Abs(A - B) - A*L - I*B*C*L/Abs(A - B))/(A - B))/(4*C**3*L**3*Abs(A - B)) + log(x + (-A*C*L/(A - B) - A*L + B*C*L/(A - B))/(A - B))/(4*C**3*L**3*(A - B)) - log(x + (A*C*L/(A - B) - A*L - B*C*L/(A - B))/(A - B))/(4*C**3*L**3*(A - B)))
```

As you can see it contains an "I", I think that is imaginary constant.

If I try to calculate the same integral in wolframalpha.com (http://www.wolframalpha.com/input/?i=integrate+%281%2F+%28+%28A+%2B+%28B-A%29%2FL*x%29%5E4+-+C%5E4++%29+%29+) it gives me a "real" equations.

Thanks

