# 17219: Prime sieve is never extended and always fails the conditional test

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17219](https://github.com/sympy/sympy/issues/17219) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2019-07-18 |
| **Updated** | 2019-07-21 |

## Body

I was working on a project Euler problem which showcased a massive difference in the execution time between my iPad (Apple A10X Fusion) running Pythonista and my i7 MacBook Pro (Intel(R) Core(TM) i7-2820QM CPU @ 2.30GHz) when working with prime numbers. 

**A10X execution time**: _1.4604 seconds_
**i7-2820QM execution time** : _678.6817 seconds_
```python
x = """
from sympy import prime
from sympy import isprime
remaining = 600851475143
factors = []
index = 1

while remaining != 1:
    if isprime(remaining):
        factors.append(remaining)
        remaining = remaining // remaining
        break
    elif remaining % prime(index) == 0:
        remaining = remaining // prime(index)
        factors.append(prime(index))
    else:
        index += 1
print(factors)
"""
print(timeit.timeit(x,number=100))
```

This left me very puzzled and I looked into the issue using the profiler which lead me to the `ntheory/generate.py` file on both devices. 
Pythonista on the iPad is using a much older version of `sympy 0.7.4.1` and within the `prime(n)` function the sieve is returned `if n > 1`. 

After looking at `version 1.4` in the debugger I can see that the sieve is never actually extended as it is never returned - the act of returning the sieve is what calls the extend function within `def prime(nth):` line 319
Line number 371 means a sieve is never returned and thus cannot be extended     
``` python
    n = as_int(nth)
    if n < 1:
        raise ValueError("nth must be a positive integer; prime(1) == 2")
    if n <= len(sieve._list):
        return sieve[n]
#### do binary search instead --- snip 
       while a < b:
        mid = (a + b) >> 1
        if li(mid) > n:
            b = mid
```
## Solution - poor solution - as it puts us back into a worse case scenario for single large prime(n) calculations
When returning the sieve for my use case the execution time is greatly decreased back down to expected levels
``` python
    n = as_int(nth)
    if n < 1:
        raise ValueError("nth must be a positive integer; prime(1) == 2")
    # if n <= len(sieve._list):
    return sieve[n] #<-- act of returning here means binary search is never done
```
New execution times (after `sudo purge` is run to ensure no in memory objects)
**i7-2820QM execution time** : _1.989 seconds_
This looks much better and more inline with what one would expect. 

# but wait :(
``` python
y = """
from sympy import prime
prime(10**6)
"""
print(timeit.timeit(y,number=1))
```
i7-2820QM execution time **RETURN SIEVE** : _ 7.4506 seconds_
i7-2820QM execution time **Do NOT return SIEVE and run search isntead** : _ 1.0349 seconds_

So, I guess the problem here is the repetition. Once the sieve is calculated it is faster to look it up again instead of constantly searching when you might have searched for it before as I demonstrate by executing 100 runs - the sieve is identical while the bSearch is much slower. 


# summary 
- Prime Sieve is never extended thus never returned.
- Running a prime sieve extend after the search negates any time savings gained by running a search in the 1st place.


not sure what to do here... I've taken a stab at fixing this but it really depends on the nature of the problem being solved - so I'm at a loss. 
I do not think the user's code should have to take this performance hit into account and extend the sieve manually (which works). 
