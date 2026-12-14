# 26523: Wrong result for digamma integral representation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26523](https://github.com/sympy/sympy/issues/26523) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite`, `integrals.meijerg`, `limits` |
| **Opened** | 2024-04-21 |
| **Updated** | 2024-05-30 |

## Body

I was trying to evaluate the following integral using sympy 1.12 (see complete list of packages below)

<details>
<summary><code>package list</code></summary>

```shell
# packages in environment at /home/user/anaconda3/envs/sympy:
#
# Name                    Version                   Build  Channel
_libgcc_mutex             0.1                        main  
_openmp_mutex             5.1                       1_gnu  
bzip2                     1.0.8                h5eee18b_5  
ca-certificates           2024.3.11            h06a4308_0  
expat                     2.6.2                h6a678d5_0  
ld_impl_linux-64          2.38                 h1181459_1  
libffi                    3.4.4                h6a678d5_0  
libgcc-ng                 11.2.0               h1234567_1  
libgomp                   11.2.0               h1234567_1  
libstdcxx-ng              11.2.0               h1234567_1  
libuuid                   1.41.5               h5eee18b_0  
mpmath                    1.3.0           py312h06a4308_0  
ncurses                   6.4                  h6a678d5_0  
openssl                   3.0.13               h7f8727e_0  
pip                       23.3.1          py312h06a4308_0  
python                    3.12.3               h996f2a0_0  
readline                  8.2                  h5eee18b_0  
setuptools                68.2.2          py312h06a4308_0  
sqlite                    3.41.2               h5eee18b_0  
sympy                     1.12            py312h06a4308_0  
tk                        8.6.12               h1ccaba5_0  
tzdata                    2024a                h04d1e81_0  
wheel                     0.41.2          py312h06a4308_0  
xz                        5.4.6                h5eee18b_0  
zlib                      1.2.13               h5eee18b_0
```
</details>

```python
import sympy as sym
t, z = sym.symbols('t z')
integrate((1 - t**z) / (1 - t), (t, 0, 1))  # Should evaluate to digamma(z+1) + EulerGamma
```
The integration returns `oo + I*pi`. The integral is a standard representation for the [digamma function](https://en.wikipedia.org/wiki/Digamma_function#Integral_representations).
sympy is able to do the integral correctly for the different concrete values of `z` I have tried, but not for the general value of `z`.
The integral also gives the incorrect result even if I add the constrain that `z` is positive.

Also, sympy doesn't seem to be able to recognise the integral representation of the [polygamma functions](https://en.wikipedia.org/wiki/Polygamma_function#Integral_representation), though in that case it simply returns the unevaluated integral.
