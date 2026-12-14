# 26993: Rust codegen is broken

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26993](https://github.com/sympy/sympy/issues/26993) |
| **State** | open |
| **Labels** | `codegen`, `printing` |
| **Opened** | 2024-08-24 |
| **Updated** | 2025-04-13 |

## Body

python 3.10
sympy: installed from the `master` branch (commit `e676df8`)

## Problem:
Results contains `**` operators, which is not the syntax in rust.
```py
import sympy as sp
from sympy.utilities.codegen import codegen
def gen_rust(fn_name, expr):
    return codegen(
        (fn_name, expr),
        language="Rust",
        prefix="rust_code"
    )[0][1]

# 定义符号
a11, a12, a21, a22 = sp.symbols('a11 a12 a21 a22', real=True)

# 定义矩阵 a
a = sp.Matrix([[a11, a12], [a21, a22]])

# 定义单位矩阵
eye = sp.Matrix.eye(2)

# 计算正交性误差的 Frobenius 范数
orth = (a @ a.T - eye).norm(2)  # 使用 Frobenius 范数

# 对向量 [a11, a12, a21, a22] 求导
grad_orth = sp.Matrix([
    sp.diff(orth, a11),
    sp.diff(orth, a12),
    sp.diff(orth, a21),
    sp.diff(orth, a22)
])
print(gen_rust("grad_orth_0", grad_orth[0]))
```
result:
```text
/*
 *                     Code generated with SymPy 1.14.dev
 *
 *              See http://www.sympy.org/ for more information.
 *
 *                       This file is part of 'project'
 */

fn grad_orth_0(a11: f64, a12: f64, a21: f64, a22: f64) -> f64 {

    // unsupported: Heaviside
    // unsupported: Heaviside
    let out1 = -a11 + a11.powi(3) + a11*a12.powi(2) + a11*a21.powi(2) - 1_f64/2.0*a11*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).sqrt() + a12*a21*a22 - 1_f64/4.0*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).sqrt()*(1_f64/2.0)*2.0*a11 - 2.0*a22*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21 + (1_f64/2.0)*2.0*a11 + 2.0*a22*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21).recip()*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).recip()*Heaviside(sqrt(a11**4/2 + a11**2*a12**2 + a11**2*a21**2 - a11**2 + 2*a11*a12*a21*a22 + a12**4/2 + a12**2*a22**2 - a12**2 + a21**4/2 + a21**2*a22**2 - a21**2 + a22**4/2 - a22**2 - sqrt((a11**2 - 2*a11*a22 + a12**2 + 2*a12*a21 + a21**2 + a22**2)*(a11**2 + 2*a11*a22 + a12**2 - 2*a12*a21 + a21**2 + a22**2))*(a11**2 + a12**2 + a21**2 + a22**2 - 2)/2 + 1) - sqrt(a11**4/2 + a11**2*a12**2 + a11**2*a21**2 - a11**2 + 2*a11*a12*a21*a22 + a12**4/2 + a12**2*a22**2 - a12**2 + a21**4/2 + a21**2*a22**2 - a21**2 + a22**4/2 - a22**2 + sqrt((a11**2 - 2*a11*a22 + a12**2 + 2*a12*a21 + a21**2 + a22**2)*(a11**2 + 2*a11*a22 + a12**2 - 2*a12*a21 + a21**2 + a22**2))*(a11**2 + a12**2 + a21**2 + a22**2 - 2)/2 + 1))*(-a11.powi(2) + (1_f64/2.0)*a11.powi(4) - a12.powi(2) + (1_f64/2.0)*a12.powi(4) - a21.powi(2) + (1_f64/2.0)*a21.powi(4) - a22.powi(2) + (1_f64/2.0)*a22.powi(4) + a11.powi(2)*a12.powi(2) + a11.powi(2)*a21.powi(2) + a12.powi(2)*a22.powi(2) + a21.powi(2)*a22.powi(2) - 1_f64/2.0*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).sqrt()*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0 + 2.0*a11*a12*a21*a22 + 1.0).sqrt().recip() - a11 + a11.powi(3) + a11*a12.powi(2) + a11*a21.powi(2) + (1_f64/2.0)*a11*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).sqrt() + a12*a21*a22 + (1_f64/4.0)*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).sqrt()*(1_f64/2.0)*2.0*a11 - 2.0*a22*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21 + (1_f64/2.0)*2.0*a11 + 2.0*a22*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21).recip()*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).recip()*Heaviside(-sqrt(a11**4/2 + a11**2*a12**2 + a11**2*a21**2 - a11**2 + 2*a11*a12*a21*a22 + a12**4/2 + a12**2*a22**2 - a12**2 + a21**4/2 + a21**2*a22**2 - a21**2 + a22**4/2 - a22**2 - sqrt((a11**2 - 2*a11*a22 + a12**2 + 2*a12*a21 + a21**2 + a22**2)*(a11**2 + 2*a11*a22 + a12**2 - 2*a12*a21 + a21**2 + a22**2))*(a11**2 + a12**2 + a21**2 + a22**2 - 2)/2 + 1) + sqrt(a11**4/2 + a11**2*a12**2 + a11**2*a21**2 - a11**2 + 2*a11*a12*a21*a22 + a12**4/2 + a12**2*a22**2 - a12**2 + a21**4/2 + a21**2*a22**2 - a21**2 + a22**4/2 - a22**2 + sqrt((a11**2 - 2*a11*a22 + a12**2 + 2*a12*a21 + a21**2 + a22**2)*(a11**2 + 2*a11*a22 + a12**2 - 2*a12*a21 + a21**2 + a22**2))*(a11**2 + a12**2 + a21**2 + a22**2 - 2)/2 + 1))*(-a11.powi(2) + (1_f64/2.0)*a11.powi(4) - a12.powi(2) + (1_f64/2.0)*a12.powi(4) - a21.powi(2) + (1_f64/2.0)*a21.powi(4) - a22.powi(2) + (1_f64/2.0)*a22.powi(4) + a11.powi(2)*a12.powi(2) + a11.powi(2)*a21.powi(2) + a12.powi(2)*a22.powi(2) + a21.powi(2)*a22.powi(2) + (1_f64/2.0)*(a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0*a11*a22 + 2.0*a12*a21*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) + 2.0*a11*a22 - 2.0*a12*a21).sqrt()*a11.powi(2) + a12.powi(2) + a21.powi(2) + a22.powi(2) - 2.0 + 2.0*a11*a12*a21*a22 + 1.0).sqrt().recip();
    out1

}
```
(use ctrl-f to find `**` in it)

I wonder is my misuse or the function itself is broken.
Thanks a lot in advance!

