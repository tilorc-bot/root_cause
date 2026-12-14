# 16718: Adding an attribute to the Basic class (Querry)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16718](https://github.com/sympy/sympy/issues/16718) |
| **State** | open |
| **Labels** | `core`, `polys` |
| **Opened** | 2019-04-24 |
| **Updated** | 2019-04-25 |

## Body

Hi, 

I'm working on trying to make expand faster for a specific use case of mine (I only get polynomials to expand but all of them have pretty high orders). A lot of the time that is lost in expand is due to expand going through a lot of recursive calls which do nothing unless a certain class is present in the polynomial. So, I figured it would make sense to just store all the internal classes a polynomial has in a property which is just a set and keep adding to it when the polynomials are built.

I have two problems with this:

1. When I added `internal_classes` and checked it's contents in a newly initiated symbol it had both Mul and Add. 
2. This might be because of something that happens during import so I tried to reset it before the object is returned, which gave me an error saying that `internal_classes` is read-only

I tried checking the metaclass to figure out where this was being changed to read-only but I couldn't find it. Where should I be looking to change this?

Does this approach seem viable? I got expand running without deep on multiple processes and that sped things up a little but my system crashed on the polynomials I am interested in because it used more than 8gb of swap space. The only other option seems to be to run multiple processes using the hints directly, which could again give way to the recursive calls issue.

Should I be trying something else entirely? Would you have any pointers?
