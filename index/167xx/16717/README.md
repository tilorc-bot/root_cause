# 16717: Implementing Euler's notation for LaTeX of Derivative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16717](https://github.com/sympy/sympy/issues/16717) |
| **State** | open |
| **Labels** | `Enhancement`, `printing.latex` |
| **Opened** | 2019-04-24 |
| **Updated** | 2020-07-20 |

## Body

Hello I'm implementing [Euler's notation](https://en.wikipedia.org/wiki/Notation_for_differentiation#Euler's_notation) for LaTeX of ` Derivative`, I've viewed #14416 and #4719 and I have some questions.
1. Is this work worthy, or will it make code ambiguous?
2. Is this notation acceptable? Or subscript notation better?
Euler's notation: <img src="https://user-images.githubusercontent.com/24358108/56633802-40cdd380-6692-11e9-951d-f29cedfd5d77.png" height = "18" />; Subscript notation: <img src="https://user-images.githubusercontent.com/24358108/56633803-40cdd380-6692-11e9-9300-e7f1c0a0a922.png" height = "18" />.
3. I'm not sure of some details of Euler's notation.
   1. Is simply <img src="https://user-images.githubusercontent.com/24358108/56633802-40cdd380-6692-11e9-951d-f29cedfd5d77.png" height = "18" /> OK or <img src="https://user-images.githubusercontent.com/24358108/56633809-41ff0080-6692-11e9-92f9-51d0d5b1535e.png" height = "18" /> better?
   2. <img src="https://user-images.githubusercontent.com/24358108/56633804-41666a00-6692-11e9-8e4d-294efb577128.png" height = "18" /> or <img src="https://user-images.githubusercontent.com/24358108/56633807-41666a00-6692-11e9-84a3-3714d82a8a62.png" height = "18" />?
   3. When it comes to substituting the symbol for a number in a single variable function, like `f(x).diff(x).subs(x, 0)`, is <img src="https://user-images.githubusercontent.com/24358108/56633811-42979700-6692-11e9-8607-46c8a5fe1d21.png" height = "18" /> better or just keep <img src="https://user-images.githubusercontent.com/24358108/56633810-41ff0080-6692-11e9-997f-02e14dce6a49.png" height = "18" />?

Is there anything I didn't think of?
I will appreciate it if someone can give some advice.
