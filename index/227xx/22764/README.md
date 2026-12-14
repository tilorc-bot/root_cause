# 22764: Printing modifies internal expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22764](https://github.com/sympy/sympy/issues/22764) |
| **State** | open |
| **Labels** | `printing`, `unevaluated` |
| **Opened** | 2021-12-29 |
| **Updated** | 2022-01-30 |

## Body

It looks like printing expressions with `math_ml` (presentational or content) and `latex` unnecessarily modifies the sympy expression. Here's an example with a scientific number notation:

```
def test_printing():
    expr = sympify("3.5*10**(-5)", evaluate=False)
    print("str:", str(expr))
    print("srepr:", srepr(expr))
    print("MATHML:")
    print_mathml(expr)
    print("Presentation MATHML:")
    print_mathml(expr, printer='presentation')
    print("Latex:", latex(expr))
```

This prints:
```
str: 3.5/10**5
srepr: Mul(Float('3.5', precision=53), Pow(Integer(10), Integer(-5)))
MATHML:
<apply>
        <divide/>
        <cn>3.50000000000000</cn>
        <cn>100000</cn>
</apply>

Presentation MATHML:
<mrow>
        <mfrac>
                <mn>3.5</mn>
                <mn>100000</mn>
        </mfrac>
</mrow>

Latex: \frac{3.5}{100000}
```

As we can see:

- `str` and `srepr` nicely reflect the original input, since the `evaluate=False` flag is passed
- `print_mathml` and `latex` strongly modify the input

I think this modification is unnecessary and harmful. Can this be changed? The srepr shows that actually all information would be there to print it correctly?
