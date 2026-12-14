# 26967: Conversion of an expression to rust does not promote integers to float, yielding invalid rust code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26967](https://github.com/sympy/sympy/issues/26967) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2024-08-16 |
| **Updated** | 2024-08-29 |

## Body

Hello,

tried the following sympy/python snippet :

```python
import sympy
from sympy.printing.rust import rust_code

a = sympy.Symbol('a')
expr  = 2.0 + 16 / a**2
print(rust_code(expr))
```

output:

```console
2.0 + 16/a.powi(2)
```

we can see sympy assumes a is a float (which is fine) as it calls the powi method (https://doc.rust-lang.org/std/index.html?search=powi) on it

however 16 is left as an integer, the 16 / a.powi(2) will not compile as a.powi(2) will be an f64 in my case and the division between an integer and an f64 is not defined in rust (no implicit conversion in that case)

```console
   Compiling playground v0.0.1 (/playground)
error[E0277]: cannot divide `{integer}` by `f64`
 --> src/main.rs:3:22
  |
3 |     let c = 2.0 + 16 / a.powi(2);
  |                      ^ no implementation for `{integer} / f64`
  |
  = help: the trait `Div<f64>` is not implemented for `{integer}`
...
```

I understand this is a case that probably did not arise too much with other languages like C where some automatic conversions can happen.

Not sure what the best approach here is for sympy, I'm not familiar enough with the package.

Cheers
