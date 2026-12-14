# 26949: Troubles with untreated 0^t

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26949](https://github.com/sympy/sympy/issues/26949) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-11 |
| **Updated** | 2024-08-13 |

## Body

Sympy seems to ignore cases when $0^t$ is encountered in evaluations. Many unexpected issues stem from that.

**Expectation:**

$$\int_0^1 x^t\\, \mathrm{d}x = \frac{1}{t+1},\\, t\gt -1.$$

**Sympy Result:**

$$\begin{equation}
\int_0^1 x^t\\,\mathrm{d}x = 
\begin{cases}
    - \frac{0^{t + 1}}{t + 1} + \frac{1}{t + 1} & \text{for}\\: t > -\infty \wedge t < \infty \wedge t \neq -1 \\
\infty & \text{otherwise}
\end{cases}
\end{equation}$$

### <a id="unrestricted"></a> 1. Unrestricted $t$

* A wrong result.
* A wild condition returned.

```python
from sympy import Symbol, integrate

x = Symbol('x')
t = Symbol('t')
f = x**t

I = integrate(f, (x, 0, 1))
print(I)

>> Piecewise((-0**(t + 1)/(t + 1) + 1/(t + 1), (t > -oo) & (t < oo) & Ne(t, -1)), (oo, True))
```

### <a id="real-t"></a> 2. $t$ is `real`
* A wrong result.
* A more reasonable condition returned.

```python
t = Symbol('t', real=True)
f = x**t

I = integrate(f, (x, 0, 1))
print(I)

>> Piecewise((-0**(t + 1)/(t + 1) + 1/(t + 1), Ne(t, -1)), (oo, True))
```

### <a id="nonnegative-t"></a> 3. $t$ set to `nonnegative`
* A correct result returned
* Condition missing

```python
t = Symbol('t', real=True, nonnegative=True)
f = x**t

I = integrate(f, (x, 0, 1))
print(I)

>> 1/(t + 1)
```
Omits $t\in(-1, 0)$ and condition is missing altogether.

### 4. $0^t$ should be treated
$$\begin{equation}
h(t) := -\frac{0^{t+1}}{t+1} = 
\begin{cases}
    0 & t\gt -1\\ 
    \text{NaN} & t\leq -1 \end
{cases}
\end{equation}$$

In Sympy context, we may write

$$\begin{equation}
h(t) = 
\begin{cases}
    0 & \quad t \gt -1 \\
    \infty & \quad t \leq -1
\end{cases}
\end{equation}$$

since, in Sympy, $\lim_{x\to 0} 1/x \equiv \infty = \lim_{x\to 0^+} 1/x \neq \lim_{x\to 0^-} 1/x = -\infty$.

#### 4.1 Continuous domain 

* Expected: $(-1, \infty)$.

```python
from sympy import S
from sympy.calculus.util import continuous_domain

t = Symbol('t', real=True)
h = -0**(t+1)/(t+1)
domain = continuous_domain(h, t, S.Reals)

print(domain)

>> Union(Interval.open(-oo, -1), Interval.open(-1, oo))
```

Compare:

```python
print(continuous_domain(0**t, t, S.Reals))

>> Reals
```

#### 4.2 Singularities

* Uncountably many of them: $(-\infty, -1]$.

```python
from sympy.calculus.singularities import singularities

sings = singularities(h, t)

print(sings)

>> {-1}
```
