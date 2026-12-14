# 22435: sympy integration error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22435](https://github.com/sympy/sympy/issues/22435) |
| **State** | open |
| **Labels** | `floats`, `integrals` |
| **Opened** | 2021-11-06 |
| **Updated** | 2021-11-06 |

## Body

Hello, I am running this integration but the result is not right. The expected value is 1.09714285714286 but the result is giving 0.485255751108899.

![image](https://user-images.githubusercontent.com/44126443/140610960-3c660043-dd9a-4609-9b23-1d55eb9f1ade.png)

![image](https://user-images.githubusercontent.com/44126443/140611032-81ab982f-782f-4c91-b5f3-ae4363eeffb1.png)


```import sympy as sp
y=sp.Symbol('y')
fy=(y-2.4)**2*sp.sqrt(y)*0.1875
print(sp.integrate(fy,(y,0,4)))```

