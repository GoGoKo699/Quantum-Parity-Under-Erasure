"""Compute exact rational ranks of a three-arrival score operator and its prefix."""
from fractions import Fraction as Q
from itertools import product
from math import prod
def rank(rows):
    basis={}
    for r in rows:
        for i,x in enumerate(r):
            if not x:
                continue
            if i in basis:
                r[:]=[a-x*b for a,b in zip(r,basis[i])]
            else:
                basis[i]=[a/x for a in r]
                break
    return len(basis)
def ranks(spectrum):
    # Common scaling of the score does not affect support. Use a pure
    # survival vector with equal amplitudes and a diagonal average record.
    values=[prod(w) for w in product(spectrum,repeat=3)]
    L=[[Q(2,x+y) for y in values] for x in values]
    # Stack all prefix slices. This computes the span of partial amplitudes
    # directly, without merging repeated eigenvalues first.
    prefix=[r[j::3] for r in L for j in range(3)]
    return rank(prefix),rank(L)
assert ranks([1,2,4])==(5,7)
assert ranks([1,2,5])==(6,10)
print('prefix and full ranks',ranks([1,2,4]),ranks([1,2,5]))
