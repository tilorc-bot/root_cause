# 18520: different result in jacobian before and after simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18520](https://github.com/sympy/sympy/issues/18520) |
| **State** | open |
| **Labels** | `core.evalf`, `matrices` |
| **Opened** | 2020-01-30 |
| **Updated** | 2020-02-01 |

## Body

before simplification,
![Screenshot (262)](https://user-images.githubusercontent.com/43755000/73499760-4e27a380-4404-11ea-9522-75d61d9137be.png)
![Screenshot (263)](https://user-images.githubusercontent.com/43755000/73499772-5ed81980-4404-11ea-878e-db26bc1e7a3c.png)
![Screenshot (281)](https://user-images.githubusercontent.com/43755000/73594184-327ce400-454f-11ea-918d-44a4ee049f7f.png)
![Screenshot (473)](https://user-images.githubusercontent.com/43755000/73594201-60622880-454f-11ea-9210-af621347dc8c.png)


after simplification,
![Screenshot (267)](https://user-images.githubusercontent.com/43755000/73499880-ab235980-4404-11ea-9211-06efcc64c28b.png)
![jacobian_grad](https://user-images.githubusercontent.com/43755000/73500049-166d2b80-4405-11ea-928c-e42525ef19fc.png)

