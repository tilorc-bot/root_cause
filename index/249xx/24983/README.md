# 24983: init_printing/init_session shouldn't generate png math by default

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24983](https://github.com/sympy/sympy/issues/24983) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-28 |
| **Updated** | 2023-07-16 |

## Body

If you call `init_printing` or `init_session` in a Jupyter notebook, by default it generates both mathjax and png output. For example, this notebook 

<img width="1074" alt="Screen Shot 2023-03-27 at 7 15 21 PM" src="https://user-images.githubusercontent.com/71486/228101453-a244db01-bdbf-40ae-ad5a-f1bbca026f53.png">

generates this JSON:

```json
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "a724c220",
   "metadata": {},
   "outputs": [],
   "source": [
    "from sympy import *\n",
    "init_printing()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "4d700e39",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAAA0AAAArCAYAAACjHgJXAAAACXBIWXMAAA7EAAAOxAGVKw4bAAABPUlEQVRIDe2VMW7CQBBF7cABouQGHAFIbymhS5srwA2gtFtSpiRlKpLcAAqfICWlWzpER2neXy3WetdWonQgRvramdn5u57xaDYuyzJqkizL+vi/wAB978Z0XYPNW+x3sAND0AOB+CSd+KIoDpiy6LZAbgLPHxxXki3SGRfi3qZw5//v2G9Y2kdNKnkC6sUfUIAVewvWKCDJ+ZuccfVaU7vEnOI0TZtnWGsZrh1RleYSO+JfOVXvE0NjTnnGQMOkTRbETcxgsQQFroBID2AJ9BrKXoOIOE2mqAP02h1wvCVJUuR5/oz9gb1Bf0RfK5i9LbqRrmWbE6xvhO/V6rrRzDprm6VWCIJ1694J6ONz7ZCEZwKU10l6J8Vdq5s4UQmrep9uAH6N55pUJLwiFA2fM6oxMFySNmdewLdnG/MIWJ5aYR6r8pQAAAAASUVORK5CYII=\n",
      "text/latex": [
       "$\\displaystyle \\frac{1}{\\pi}$"
      ],
      "text/plain": [
       "1\n",
       "─\n",
       "π"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "1/pi"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2791a4c8",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.9.15"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

```

Notice the `"image/png": "iVBORw0KGgoAAAANSUhEUgAAAA0AAAArCAYAAACjHgJXAAAACXBIWXMAAA7EAAAOxAGVKw4bAAABPUlEQVRIDe2VMW7CQBBF7cABouQGHAFIbymhS5srwA2gtFtSpiRlKpLcAAqfICWlWzpER2neXy3WetdWonQgRvramdn5u57xaDYuyzJqkizL+vi/wAB978Z0XYPNW+x3sAND0AOB+CSd+KIoDpiy6LZAbgLPHxxXki3SGRfi3qZw5//v2G9Y2kdNKnkC6sUfUIAVewvWKCDJ+ZuccfVaU7vEnOI0TZtnWGsZrh1RleYSO+JfOVXvE0NjTnnGQMOkTRbETcxgsQQFroBID2AJ9BrKXoOIOE2mqAP02h1wvCVJUuR5/oz9gb1Bf0RfK5i9LbqRrmWbE6xvhO/V6rrRzDprm6VWCIJ1694J6ONz7ZCEZwKU10l6J8Vdq5s4UQmrep9uAH6N55pUJLwiFA2fM6oxMFySNmdewLdnG/MIWJ5aYR6r8pQAAAAASUVORK5CYII=\n",`, which is a png of the LaTeX:

![image](https://user-images.githubusercontent.com/71486/228102514-0260c43d-32c4-42a3-bbd4-e5b2799fc6f1.png)

It does this by default as long as latex is installed.

This can be controlled by the `use_latex` flag. If it is `True` (the default), it generates both png and mathjax. 

However, I don't know if it really should generate a png by default. 

- It is slow (it calls out to latex to generate the png with each output)
- It makes the notebook file size much bigger than it otherwise would be
- PNGs are generally bad for accessibility and look worse than natively rendered latex with something like mathjax. 
- Some notebook renderers will prefer them over latex, resulting in worse looking output. This is an upstream issue with jupyter, but it's been an issue forever.

I think we should change the default of `use_latex` to be `'mathjax'`. The only benefit of png images is in renderers that don't support mathjax, like the qtconsole. We can detect if the frontend is the notebook and default to mathjax there and the current `True` otherwise. 
