# 25482: [GSoC] Ambiguous Expressions in the LaTeX Parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25482](https://github.com/sympy/sympy/issues/25482) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-08 |
| **Updated** | 2026-03-26 |

## Body

## Background

One of the benefits of rewriting the LaTeX parser in Lark is that we can inform the user when an input string is ambiguous. For example, if the user runs `parse_latex(r"x(y + z)")`, the ANTLR parser has no way of knowing whether the user wanted `x` to be function, which would make `x(y + z)` a function application, or if `x`, `y`, and `z` are variables and this is just multiplication.

With Lark, however, we get an ambiguous tree, and the tree contains all the possible interpretations of the input string. For example, if we run `parse_latex_lark(r"x(y + z)")`, we get
```
Tree('_ambig', [x(y + z), x*(y + z)])
```
Here, the first element interprets the input as a function application, and the second one interprets it as multiplication.

As it stands, the user cannot really do anything with this information. There are some things about this feature which need to be discussed and handled in order for this to be useful.

## Ambiguous Expressions

The first thing we need to understand is what exactly is flagged as an ambiguous expression by the parser, as of right now.

### Reasonable Ambiguous Expressions

There are some expressions that people regularly use, which are flagged as ambiguous expressions. Here's a representative list:
* `expression = f(x)`
  * The parser can’t tell if `f` is a function or a one-letter variable.
* `expression = \frac{d f(x)}{dx}`
  * Derivative feature is not yet implemented. Apart from that, I think this expression is also suffering from the same issue as the above example.
* `expression = \int_{f(a)}^{f(b)} f(z) dz`
  * Again, the parser can’t tell if `f(a)` is a function application or a one-letter variable.

### Incorrect Ambiguous Expressions

The expressions on this list should not be an ambiguous expression, as their meaning is unambiguous. However, the parser incorrectly interprets it in multiple ways for some reason.

* `expression = a \negthinspace b`
  * In this case, the `\negthinspace` is not ignored correctly for some reason. This expression is clearly an implicit multiplication, but the parser thinks it's a relation and interprets it as `a \ne (gthinspace b)` where everything in the parentheses is handled as implicit multiplication.
* `expression = a \negmedspace b`
* `expression = a \negthickspace b` 
  * The same thing happens to the above two expressions.

There is no easy way to fix this. The best way to fix this, in my opinion, is to make the Lark-based LaTeX parser space-sensitive. This is not an easy thing to do and will require some careful work.

## Choosing Ambiguous Expressions

Once the user is notified that an input string is ambiguous, we need some kind of framework to allow the user to do something with that knowledge. Rewriting the expression in an unambiguous manner is often not an option. For example, if I have a derivative like `\frac{d f(x)}{dx}`, I cannot somehow make the `f(x)` part unambiguous so that the parser doesn't complain.

We will need to discuss how we go about this, as I am not sure how to tackle this issue.

One option is to allow the user to choose with interpretation they meant. Something like "Here are the possible interpretations. Please enter `1` for Interpretation A, `2` for Interpretation B, etc." I am not a big fan of this option as it is inelegant and also not conducive to piping the output of `parse_latex_lark` to other SymPy functions because it requires human intervention every time an expression that is possibly ambiguous is encountered.
