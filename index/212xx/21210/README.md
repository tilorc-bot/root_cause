# 21210: gotcha: int(int1/int2) not always int1//int2 -- Python int vs SymPy Integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21210](https://github.com/sympy/sympy/issues/21210) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2021-03-31 |
| **Updated** | 2021-10-01 |

## Body

It seems that the Chinese Remainder Theorem is buggy when using large numbers. I used it for a simple implementation of Rabin's Cryptosystem: 
```Python
from sympy.ntheory.modular import crt

def rabin_encrypt(m, N):
    c = pow(m, 2, N)
    return c

def rabin_decrypt(c, p, q):
    mp = pow(c, int((p+1)/4), p)
    mq = pow(c, int((q+1)/4), q)

    m1 = crt([p, q], [mp, mq])[0]
    m2 = crt([p, q], [-mp, mq])[0]
    m3 = crt([p, q], [-mp, -mq])[0]
    m4 = crt([p, q], [mp, -mq])[0]
    lst = (m1, m2, m3, m4)
    print(lst)
```

If I set the following example from [wikipedia](https://en.wikipedia.org/wiki/Rabin_cryptosystem#Example), i works fine:
```Python
p = 11
q = 7
N = p*q
m = 20
c = rabin_encrypt(m, N)
rabin_decrypt(c, p, q)
````
This gives (64, 57, 13, 20), which is correct.

But when i use for example
```Python
# here p and q are primes with ~60 bits length
p = 815091171961002187
q = 667563880096881863
N = p*q
m = 20
```
The decrypted values are (419020107013806394404449947960025724, 278384378059303126384458403344442938, 125105318373194985492190867263608657, 265741047327698253512182411879191443). One of the solutions should be the original message m = 20.
