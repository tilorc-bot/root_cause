# 27936: Support for Heaviside function in Rust codegen

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27936](https://github.com/sympy/sympy/issues/27936) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-04-12 |
| **Updated** | 2025-04-12 |

## Body

Currently as  https://github.com/sympy/sympy/issues/26993 says, heaviside function is not supported in rust codegen.

I have made my implementation on heaviside function rust codegen. I wonder this style of generated rust code is acceptable:

```py
import sympy as sp
from sympy.utilities.codegen import codegen


def gen_rust(fn_name, expr):
    return codegen((fn_name, expr), language="Rust", prefix="rust_code")[0][1]

print(gen_rust("grad_orth_0", sp.Heaviside(a11 + a12, 0.3 * a21 - a22)))
```

```rust
fn grad_orth_0(a11: f64, a12: f64, a21: f64, a22: f64) -> f64 {

    let out1 = {
        let __cond = a11 + a12;
        if __cond > 0.0 { 1.0 } else if __cond == 0.0 || __cond == -0.0 { 0.3*a21 - a22 } else { 0.0 }
    };
    out1

}
```

Or you prefer this style:

```rust
fn grad_orth_0(a11: f64, a12: f64, a21: f64, a22: f64) -> f64 {

    let out1 = if (a11 + a12) > 0.0 { 1.0 } else if (a11 + a12) == 0.0 || (a11 + a12) == -0.0 { 0.3*a21 - a22 } else { 0.0 };
    out1

}
```

I also want to know if this can be an acceptable implementation. If so, I am planning to support more currently unsupported functions in rust code generator.
