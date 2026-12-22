"""Formal identities (1) and (3) in secondary.md on three arguments."""
from collections import Counter
from dataclasses import dataclass


@dataclass
class P:
    terms: Counter

    def __add__(self, other):
        result = self.terms.copy()
        result.update(other.terms)
        return P(result)

    def __neg__(self):
        return P(Counter({t: -v for t, v in self.terms.items()}))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        result = Counter()
        for t, v in self.terms.items():
            for s, w in other.terms.items():
                result[tuple(sorted(t + s))] += v*w
        return P(result)

    def zero(self):
        return all(v % 3 == 0 for v in self.terms.values())


names = ('a', 'b', 'u', 'x', 'W_a', 'W_b', 'V_a', 'V_b', 'S', 'R')
g, h, k = ({n: P(Counter({(f'{n}_{i}',): 1})) for n in names}
           for i in range(3))


def multiply(s, t):
    result = {n: s[n]+t[n] for n in names}
    for c in ('a', 'b'):
        result['W_'+c] += s[c] * t['u']
        result['V_'+c] += s[c] * t['x']
    for tag, value, target in [('W', 'u', 'S'), ('V', 'x', 'R')]:
        result[target] += (s['a']*t[tag+'_b']+s['b']*t[tag+'_a']
                           + s['a']*s['b']*t[value])
    return result


def L(s, c):
    return s['W_'+c]-s[c]*s['u']


def M(s):
    return s['S']-s['a']*s['W_b']-s['b']*s['W_a']+s['a']*s['b']*s['u']


def B(s, t):
    return L(s, 'a')*t['b']+L(s, 'b')*t['a']-s['u']*t['a']*t['b']


def difference(s, t):
    return (L(s, 'a')*t['V_b']+L(s, 'b')*t['V_a']-M(s)*t['x']
            -s['u']*t['R'])


gh, hk = multiply(g, h), multiply(h, k)
left, right = multiply(gh, k), multiply(g, hk)
assert all((left[n]-right[n]).zero() for n in names)
assert (M(g)+M(h)-M(gh)-B(g, h)).zero()
for f in (B, difference):
    assert (f(h, k)-f(gh, k)+f(g, hk)-f(g, h)).zero()
print('Passed on 30 independent formal variables modulo three.')
