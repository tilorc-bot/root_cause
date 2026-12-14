# 21232: Support JAX for lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21232](https://github.com/sympy/sympy/issues/21232) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-04-02 |
| **Updated** | 2024-04-18 |

## Body

[JAX](https://github.com/google/jax) is very useful and it would be nice is `sympy` supported `lambdify`ing expressions using it. I can see a couple different features

- [ ] Swap `numpy` and `scipy` calls for `jax.numpy` and `jax.scipy` when available.
- [ ] Replace derivatives of scalar valued functions with JAX derivatives so that e.g., `Derivative(f(x,y), (x,2))` maps to `jax.grad(jax.grad(f, 0), 0)`
- [ ] Jacobian or Jacobian-vector products of `Array`. This seems less straightforward or meaningful since each array element is treated separately and not required to have the same arguments.
