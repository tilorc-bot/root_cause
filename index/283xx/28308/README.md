# 28308: Problem with taking an integral by substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28308](https://github.com/sympy/sympy/issues/28308) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-08-09 |
| **Updated** | 2025-08-11 |

## Body

I'm trying to take the following integral using sympy to no avail:

```python
>>> integrate(x*exp(-(x-x0)**2), (x, 0, k))
```
<img width="170" alt="Image" src="https://github.com/user-attachments/assets/16839e01-7aa0-49a3-99f0-9ed5eaa744b7" />

If I 'help' it by adding and subtracting the same expression, it works fine:

```python
>>> sp.integrate((x-x0)*sp.exp(-(x-x0)**2)+x0*sp.exp(-(x-x0)**2), (x, 0, k))
```

<img width="370" alt="Image" src="https://github.com/user-attachments/assets/ac2175cd-8b33-4f88-8e62-186cf2e4cbdf" />

Is there any way to automate this process?

Wolfram Alpha takes it easily without any hints from user's side:

<img width="600" alt="Image" src="https://github.com/user-attachments/assets/ac5b7310-0fdd-4558-aeee-6ba70a153899" />
